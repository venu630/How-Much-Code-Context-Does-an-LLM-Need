#!/usr/bin/env python3
"""
STAGE 3 -- design the initial calibration batch (PROPOSAL ONLY).  [v2]

Selects ~18 informative multi-category combinations from the 2047 nonempty
subsets enumerated in Stage 2.

  NO dataset is materialised.
  NO Qwen is executed.

SELECTION METHOD -- deterministic stratified max-min (farthest point) design.

Stratification by cardinality, quotas fixed in advance:

    size 2      4      the only regime where m_S is large enough that a floor
    size 3      3      violation is detectable well above the 1.786 pp
    size 4      3      measurement resolution
    size 5-6    3
    size 7-8    2
    size 9      1      mandatory
    size 10     1      mandatory
    size 11     1      mandatory, the unique full subset
                --
                18

DISTANCE. Two subsets are compared both as sets and as feature vectors:

    D_J(A,B)    = 1 - |A n B| / |A u B|                    Jaccard set distance
    D_F(A,B)    = Euclidean distance over four features, each min-max
                  normalised across all 2047 nonempty subsets, divided by
                  sqrt(4) so it lands in [0,1]:
                      m_S, d_S, T_pred_percent, sd of the constituent e_i
    D(A,B)      = 0.5 * D_J + 0.5 * D_F

Both terms are needed. Jaccard alone would treat {09,10} and {08,04} as equally
novel; the feature term alone would accept near-duplicate category sets that
happen to sit apart numerically.

BALANCE PENALTY. Category 09 (comments) alone pins m_S = 1.7857 pp across half
the subset space, so an unpenalised design would place it in almost every
selected subset and identify beta over a single anchor value. Each candidate is
penalised by the over-representation of its categories relative to a uniform
target:

    penalty(c) = mean over i in c of max(0, freq_i - target) / max(1, target)
    target     = (sum of |S| over already selected) / 11

    score(c)   = min_{S selected} D(c, S) - LAMBDA * penalty(c)

Greedy: repeatedly take the highest-scoring candidate in the stratum being
filled. Ties are broken by the lowest subset_id, so the design is fully
reproducible; the configured seed is recorded but no randomness is used.

SEEDING. The unique size-11 subset is placed first because it is a fixed corner
of the space and the sharpest test of the additive token approximation. The
size-10 and size-9 picks follow, then the remaining strata from large to small.

RULE A -- EVERY CARDINALITY IS REPRESENTED. A stratum spanning several sizes
distributes its quota round-robin across those sizes, so no cardinality inside
a stratum can be crowded out. Without this, unconstrained max-min filled
"size 5-6" with three size-5 subsets and "size 7-8" with two size-7 subsets,
leaving |S| = 6 and |S| = 8 unmeasured and creating gaps that the coarse and
smooth cardinality models of Stage 7 would have to interpolate across.

RULE B -- THE DECISIVE FLOOR TEST IS INCLUDED. Section 12 makes the minimum
anchor a hypothesis to be tested, not assumed. The test only has power where
m_S is large: a violation must exceed the 1.786 pp resolution to be readable.
The first size-2 pick is therefore the multi-category subset with the largest
m_S in the entire space, chosen by that stated criterion rather than by hand.
The remaining size-2 picks are chosen by max-min as usual.

Read-only. No model call, no benchmark execution, no test execution.
"""
import csv, hashlib, json, math, sys
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
NEW = DA / "qwen_combination_error_calibration"
FEATURES = NEW / "subset_space/qwen_all_subset_features.csv"
CFG = NEW / "configs/qwen_combination_experiment_v1.json"

LAMBDA = 0.35
N_TASKS = 56
SECONDS_PER_TASK = 2.35   # historical Qwen mean, rq1 generation_runs.jsonl

QUOTAS = [("size 2", [2], 4), ("size 3", [3], 3), ("size 4", [4], 3),
          ("size 5-6", [5, 6], 3), ("size 7-8", [7, 8], 2),
          ("size 9", [9], 1), ("size 10", [10], 1), ("size 11", [11], 1)]
FILL_ORDER = ["size 11", "size 10", "size 9", "size 7-8", "size 5-6",
              "size 4", "size 3", "size 2"]

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

cfg = json.loads(CFG.read_text())
SEED = cfg["random_seeds"]["calibration_selection_seed"]

rows = [r for r in csv.DictReader(FEATURES.open()) if r["is_empty"] == "False"]
assert len(rows) == 2047

for r in rows:
    r["cats"] = frozenset(int(x) for x in r["category_ids"].split("+"))
    r["k"] = int(r["cardinality"])
    r["m"] = float(r["m_S"])
    r["d"] = float(r["d_S"])
    r["sum_e"] = float(r["sum_error_pp"])
    r["tp"] = float(r["T_pred_percent"])
    r["tt"] = int(r["T_pred_tokens"])
    r["sd"] = math.sqrt(float(r["var_atomic_error_pp"]))

FEATS = ["m", "d", "tp", "sd"]
lo = {f: min(r[f] for r in rows) for f in FEATS}
hi = {f: max(r[f] for r in rows) for f in FEATS}
for r in rows:
    r["vec"] = [(r[f] - lo[f]) / (hi[f] - lo[f]) if hi[f] > lo[f] else 0.0 for f in FEATS]

def jaccard(a, b):
    return 1.0 - len(a & b) / len(a | b)

def dfeat(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b))) / math.sqrt(len(FEATS))

def dist(a, b):
    return 0.5 * jaccard(a["cats"], b["cats"]) + 0.5 * dfeat(a["vec"], b["vec"])

by_id = {r["subset_id"]: r for r in rows}
selected = []
sel_ids = set()
freq = {i: 0 for i in range(1, 12)}
trace = []

def pick(stratum_name, sizes, quota, force_max_m_first=False):
    # RULE A: spread the quota round-robin across the sizes in this stratum
    plan = [sorted(sizes)[j % len(sizes)] for j in range(quota)]
    for slot in range(quota):
        want = plan[slot]
        pool = [r for r in rows if r["k"] == want and r["subset_id"] not in sel_ids]
        if force_max_m_first and slot == 0:
            top = max(r["m"] for r in pool)
            best = min((c for c in pool if c["m"] == top), key=lambda c: int(c["subset_id"][1:]))
            selected.append(best); sel_ids.add(best["subset_id"])
            for i in best["cats"]:
                freq[i] += 1
            trace.append(dict(stratum=stratum_name, subset_id=best["subset_id"],
                              score=None, rule="RULE B: largest m_S among multi-category subsets",
                              min_distance_to_selected=round(
                                  min(dist(best, s) for s in selected[:-1]), 6) if len(selected) > 1 else None))
            continue
        target = (sum(s["k"] for s in selected) / 11.0) if selected else 0.0
        best, best_score = None, None
        for c in pool:
            if not selected:
                mind, pen = 1.0, 0.0
            else:
                mind = min(dist(c, s) for s in selected)
                pen = sum(max(0.0, freq[i] - target) for i in c["cats"]) / len(c["cats"])
                pen = pen / max(1.0, target)
            score = mind - LAMBDA * pen
            key = (score, -int(c["subset_id"][1:]))
            if best_score is None or key > best_score:
                best, best_score = c, key
        selected.append(best); sel_ids.add(best["subset_id"])
        for i in best["cats"]:
            freq[i] += 1
        trace.append(dict(stratum=stratum_name, subset_id=best["subset_id"],
                          score=round(best_score[0], 6), rule="max-min space filling",
                          min_distance_to_selected=round(
                              min(dist(best, s) for s in selected[:-1]), 6) if len(selected) > 1 else None))

quota_by_name = {n: (s, q) for n, s, q in QUOTAS}
for name in FILL_ORDER:
    sizes, q = quota_by_name[name]
    pick(name, sizes, q, force_max_m_first=(name == "size 2"))

selected.sort(key=lambda r: (r["k"], int(r["subset_id"][1:])))

# ---------------- reasons ----------------------------------------------------
allm = sorted(set(r["m"] for r in rows))
def band(v, series):
    q1, q2 = sorted(series)[len(series) // 3], sorted(series)[2 * len(series) // 3]
    return "low" if v <= q1 else ("high" if v >= q2 else "medium")
ms = [r["m"] for r in rows]; ss = [r["sum_e"] for r in rows]
ts = [r["tp"] for r in rows]; ds = [r["sd"] for r in rows]

MAXM_MULTI = max(r["m"] for r in rows if r["k"] >= 2)

out = []
for r in selected:
    tr = next(t for t in trace if t["subset_id"] == r["subset_id"])
    reasons = []
    if r["k"] == 11:
        reasons.append("unique full subset; sharpest test of the additive token model")
    if r["m"] == MAXM_MULTI and r["k"] >= 2:
        reasons.append("highest m_S of ANY multi-category subset (%.4f pp) - decisive floor test" % r["m"])
    elif r["m"] >= 19.0:
        reasons.append("high anchor m_S=%.4f pp; floor violation would exceed the 1.786 pp resolution" % r["m"])
    if r["tp"] >= 70:
        reasons.append("very high predicted token reduction (%.1f%%)" % r["tp"])
    elif r["tp"] <= 10:
        reasons.append("low predicted token reduction (%.1f%%)" % r["tp"])
    if r["sd"] >= sorted(ds)[int(0.9 * len(ds))]:
        reasons.append("high constituent-error variance")
    if r["sd"] <= sorted(ds)[int(0.1 * len(ds))]:
        reasons.append("low constituent-error variance (near-homogeneous categories)")
    if 9 not in r["cats"]:
        reasons.append("excludes category 09, so m_S is not pinned at the global minimum")
    if not reasons:
        reasons.append("space-filling: maximises minimum distance to the already-selected design")
    out.append(dict(
        subset_id=r["subset_id"], bitmask=r["bitmask"],
        categories=r["category_ids"], category_names=r["category_names"],
        size=r["k"], stratum=tr["stratum"],
        m_S=round(r["m"], 6), sum_error_pp=round(r["sum_e"], 6), d_S=round(r["d"], 6),
        T_pred_tokens=r["tt"], T_pred_percent=round(r["tp"], 6),
        sd_atomic_error_pp=round(r["sd"], 6),
        m_band=band(r["m"], ms), sum_error_band=band(r["sum_e"], ss),
        token_band=band(r["tp"], ts), variance_band=band(r["sd"], ds),
        min_jaccard_to_other_selected=round(
            min(jaccard(r["cats"], o["cats"]) for o in selected if o is not r), 6),
        min_combined_distance_to_other_selected=round(
            min(dist(r, o) for o in selected if o is not r), 6),
        selection_order=trace.index(tr) + 1,
        selection_reason="; ".join(reasons)))

# ---------------- validation --------------------------------------------------
fail = []
def require(c, m):
    if not c: fail.append(m); print("  [FAIL]", m)

require(len(out) == 18, "18 combinations proposed, got %d" % len(out))
require(len(set(o["subset_id"] for o in out)) == 18, "no duplicate subsets")
require(all(o["size"] >= 2 for o in out), "every proposal is multi-category")
for k in (9, 10, 11):
    require(any(o["size"] == k for o in out), "at least one size-%d subset" % k)
require(sum(1 for o in out if o["size"] == 11) == 1, "the unique size-11 subset is present")
for name, sizes, q in QUOTAS:
    n = sum(1 for o in out if o["size"] in sizes)
    require(n == q, "stratum %s holds %d, expected %d" % (name, n, q))
require(all(o["min_jaccard_to_other_selected"] > 0 for o in out), "no identical category sets")
for k in range(2, 12):
    require(any(o["size"] == k for o in out), "RULE A: cardinality %d is represented" % k)
require(max(o["m_S"] for o in out) == max(r["m"] for r in rows if r["k"] >= 2),
        "RULE B: the largest multi-category m_S is in the batch")
require(max(freq.values()) - min(freq.values()) <= 6,
        "category frequency spread is bounded, got %s" % freq)

# ---------------- write --------------------------------------------------------
cols = list(out[0].keys())
prop = NEW / "calibration/proposals/qwen_beta_calibration_batch01.csv"
with prop.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(out)

pair = []
for i, a in enumerate(out):
    for b in out[i + 1:]:
        A, B = by_id[a["subset_id"]], by_id[b["subset_id"]]
        pair.append(dict(a=a["subset_id"], b=b["subset_id"],
                         jaccard=round(jaccard(A["cats"], B["cats"]), 6),
                         combined=round(dist(A, B), 6)))
with (NEW / "calibration/proposals/qwen_beta_calibration_batch01_pairwise.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["a", "b", "jaccard", "combined"]); w.writeheader(); w.writerows(pair)

meta = dict(
    experiment="qwen_combination_error_calibration",
    stage="STAGE 3 -- initial calibration batch PROPOSAL",
    generated_at=datetime.now(timezone.utc).isoformat(),
    status="PROPOSED - NOT APPROVED, NOT MATERIALISED, NOT EXECUTED",
    n_proposed=len(out),
    method="deterministic stratified max-min (farthest point) design",
    distance="0.5 * Jaccard set distance + 0.5 * normalised Euclidean over (m_S, d_S, T_pred_percent, sd of e_i)",
    balance_penalty_lambda=LAMBDA,
    tie_break="lowest subset_id",
    seed_recorded=SEED, randomness_used=False,
    quotas={n: q for n, _, q in QUOTAS}, fill_order=FILL_ORDER,
    source_features=str(FEATURES), source_features_sha256=sha256(FEATURES),
    category_frequency=freq,
    estimated_qwen_generations=len(out) * N_TASKS,
    estimated_generation_seconds=round(len(out) * N_TASKS * SECONDS_PER_TASK, 1),
    estimated_generation_minutes=round(len(out) * N_TASKS * SECONDS_PER_TASK / 60.0, 1),
    no_datasets_materialised=True, no_qwen_execution=True,
    validation_failures=fail, result="PASS" if not fail else "FAIL")
(NEW / "calibration/proposals/qwen_beta_calibration_batch01_metadata.json").write_text(json.dumps(meta, indent=2))

# ---------------- console ------------------------------------------------------
print("PROPOSED INITIAL CALIBRATION BATCH -- %d combinations" % len(out))
print()
h = "%-7s %-3s %-26s %8s %9s %9s %9s %8s %7s" % (
    "id", "|S|", "categories", "m_S", "sum_e", "d_S", "T_tok", "T_%", "minJac")
print(h); print("-" * len(h))
for o in out:
    print("%-7s %-3d %-26s %8.4f %9.4f %9.4f %9d %8.3f %7.3f" % (
        o["subset_id"], o["size"], o["categories"], o["m_S"], o["sum_error_pp"],
        o["d_S"], o["T_pred_tokens"], o["T_pred_percent"], o["min_jaccard_to_other_selected"]))
print("-" * len(h))
print()
print("cardinality coverage:", {k: sum(1 for o in out if o["size"] == k) for k in sorted(set(o["size"] for o in out))})
print()
print("category frequency across the 18 proposals (uniform target = %.1f):" % (sum(o["size"] for o in out)/11.0))
names = {int(r["category_ids"]): r["category_names"] for r in rows if r["k"] == 1}
for i in range(1, 12):
    print("   %02d %-34s %2d  %s" % (i, names[i], freq[i], "#" * freq[i]))
print()
print("feature coverage of the proposals:")
for f, lab in [("m_S", "m_S"), ("sum_error_pp", "sum e_i"), ("T_pred_percent", "token red %"), ("sd_atomic_error_pp", "sd of e_i")]:
    v = [o[f] for o in out]
    print("   %-12s min %8.4f  max %8.4f   (space: %8.4f .. %8.4f)" % (
        lab, min(v), max(v),
        min(r[{"m_S":"m","sum_error_pp":"sum_e","T_pred_percent":"tp","sd_atomic_error_pp":"sd"}[f]] for r in rows),
        max(r[{"m_S":"m","sum_error_pp":"sum_e","T_pred_percent":"tp","sd_atomic_error_pp":"sd"}[f]] for r in rows)))
print()
print("band coverage:")
for f in ["m_band", "sum_error_band", "token_band", "variance_band"]:
    c = {}
    for o in out: c[o[f]] = c.get(o[f], 0) + 1
    print("   %-16s %s" % (f, c))
print()
js = [p["jaccard"] for p in pair]
print("pairwise set diversity over %d pairs: min %.4f  mean %.4f  max %.4f" % (len(js), min(js), sum(js)/len(js), max(js)))
print("subsets sharing no category at all: %d pairs" % sum(1 for j in js if j == 1.0))
print()
print("ESTIMATED COST: %d subsets x %d tasks = %d Qwen generations" % (len(out), N_TASKS, len(out)*N_TASKS))
print("                approx %.1f minutes of generation at the historical %.2f s/task" % (
    len(out)*N_TASKS*SECONDS_PER_TASK/60.0, SECONDS_PER_TASK))
print()
print("STAGE 3:", meta["result"], " failures:", len(fail))
print("STATUS  : PROPOSAL ONLY - nothing materialised, nothing executed")
sys.exit(0 if not fail else 1)
