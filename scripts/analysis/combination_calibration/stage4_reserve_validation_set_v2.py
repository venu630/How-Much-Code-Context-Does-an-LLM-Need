#!/usr/bin/env python3
"""
STAGE 4 -- reserve an UNTOUCHED final validation set (PROPOSAL ONLY).  [v2]

Selects 6 combinations that are quarantined from every fitting activity. They
exist only to give an honest out-of-sample estimate at Stage 11.

  NO dataset is materialised.
  NO Qwen is executed.
  These subsets must NEVER be used for model selection, hyperparameter tuning,
  active calibration, or parameter fitting.

WHY 5. The batch has to be large enough to separate a working surrogate from a
broken one, and small enough not to consume the execution budget that Stage 9
adaptive calibration and Stage 19 optimizer verification need. Each combination
costs 56 Qwen generations. Five gives 280 generations, roughly 11 minutes, and
five independent residuals across five different cardinalities. With 56 tasks
the per-combination measurement resolution is 1.786 pp, so five combinations
resolve a mean absolute error down to a fraction of one failed task -- adequate
to decide whether the surrogate is usable, which is the only decision this set
is asked to support.

CANDIDATE POOL. All 2047 nonempty subsets minus the 18 approved calibration
subsets. Singletons are excluded: their d_S is zero, they carry no information
about beta, and they are already measured exactly by the Stage 1 atomic table.

SELECTION. One subset from each of five cardinality bands

    {2,3}   {4,5}   {6,7}   {8,9}   {10}

so the validation set spans the same range the surrogate is asked to predict.
Cardinality 11 is excluded because the unique full subset is in calibration.

Within a band a subset is scored on two things, equally weighted:

  optimizer relevance   how often the subset lies on the non-dominated
                        (T_pred, E_hat_beta) frontier as beta sweeps
                        0.00 .. 1.00 in steps of 0.05, using the SAME bounded
                        form min(100, m_S + beta * d_S) that every later stage
                        uses. This is computed from atomic data only. No
                        measured combination is involved, so it cannot leak
                        information from calibration into validation.

  novelty               minimum combined distance (0.5 Jaccard + 0.5 normalised
                        feature distance, as in Stage 3) to the union of the
                        calibration batch and the validation subsets already
                        chosen, so the set is neither a copy of calibration nor
                        internally redundant.

    score(c) = 0.5 * frontier_frequency(c) + 0.5 * novelty(c)

Ties are broken by the lowest subset_id. The procedure is deterministic.

RULE C -- ONE OFF-FRONTIER ANCHOR PROBE.  The beta sweep shows that only 55 of
the 2047 subsets are ever Pareto-optimal and that EVERY one of them contains
category 09, so the entire frontier sits at the single anchor value
m_S = 1.785714 pp.  A validation set chosen purely for optimizer relevance
therefore cannot test the surrogate anywhere else, and in particular cannot
test the minimum-anchor assumption of section 12 out of sample.  A sixth
subset is added for that purpose alone: the largest-m_S subset in the 2-3 band
that is in neither the calibration batch nor the five frontier picks, chosen by
that stated criterion rather than by hand.  It is off-frontier by construction
and is reported separately from the five optimizer-relevant observations.

Read-only. No model call, no benchmark execution, no test execution.
"""
import csv, hashlib, json, math, sys
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
NEW = DA / "qwen_combination_error_calibration"
FEATURES = NEW / "subset_space/qwen_all_subset_features.csv"
CALIB = NEW / "calibration/proposals/qwen_beta_calibration_batch01.csv"

N_TASKS = 56
SECONDS_PER_TASK = 2.35
BANDS = [("2-3", [2, 3]), ("4-5", [4, 5]), ("6-7", [6, 7]), ("8-9", [8, 9]), ("10", [10])]
BETA_GRID = [round(0.05 * i, 2) for i in range(21)]

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

rows = [r for r in csv.DictReader(FEATURES.open()) if r["is_empty"] == "False"]
for r in rows:
    r["cats"] = frozenset(int(x) for x in r["category_ids"].split("+"))
    r["k"] = int(r["cardinality"]); r["m"] = float(r["m_S"]); r["d"] = float(r["d_S"])
    r["sum_e"] = float(r["sum_error_pp"]); r["tp"] = float(r["T_pred_percent"])
    r["tt"] = int(r["T_pred_tokens"]); r["sd"] = math.sqrt(float(r["var_atomic_error_pp"]))

FEATS = ["m", "d", "tp", "sd"]
lo = {f: min(r[f] for r in rows) for f in FEATS}
hi = {f: max(r[f] for r in rows) for f in FEATS}
for r in rows:
    r["vec"] = [(r[f] - lo[f]) / (hi[f] - lo[f]) for f in FEATS]

def jaccard(a, b): return 1.0 - len(a & b) / len(a | b)
def dfeat(a, b): return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b))) / 2.0
def dist(a, b): return 0.5 * jaccard(a["cats"], b["cats"]) + 0.5 * dfeat(a["vec"], b["vec"])

calib_rows = list(csv.DictReader(CALIB.open()))
calib_ids = set(r["subset_id"] for r in calib_rows)
assert len(calib_ids) == 18
by_id = {r["subset_id"]: r for r in rows}
calib = [by_id[i] for i in calib_ids]

# ---- optimizer relevance: frontier frequency across the beta sweep ----------
def ehat(r, beta): return min(100.0, r["m"] + beta * r["d"])

front_count = {r["subset_id"]: 0 for r in rows}
frontier_sizes = {}
for beta in BETA_GRID:
    pts = sorted(rows, key=lambda r: (-r["tt"], ehat(r, beta)))
    best = None; front = []
    for r in pts:                       # descending tokens: keep strict error improvements
        e = ehat(r, beta)
        if best is None or e < best - 1e-12:
            best = e; front.append(r)
    frontier_sizes[beta] = len(front)
    for r in front:
        front_count[r["subset_id"]] += 1
maxf = max(front_count.values())
for r in rows:
    r["front_freq"] = front_count[r["subset_id"]] / len(BETA_GRID)
    r["front_hits"] = front_count[r["subset_id"]]

# ---- greedy selection -------------------------------------------------------
chosen = []
for band_name, sizes in BANDS:
    pool = [r for r in rows if r["k"] in sizes and r["subset_id"] not in calib_ids
            and r["subset_id"] not in {c["subset_id"] for c in chosen}]
    ref = calib + chosen
    best, best_key = None, None
    for c in pool:
        nov = min(dist(c, s) for s in ref)
        score = 0.5 * c["front_freq"] + 0.5 * nov
        key = (score, -int(c["subset_id"][1:]))
        if best_key is None or key > best_key:
            best, best_key, best_nov = c, key, nov
    best["_band"] = band_name; best["_score"] = best_key[0]; best["_nov"] = best_nov
    chosen.append(best)

# RULE C: one off-frontier, high-anchor probe
taken = calib_ids | {c["subset_id"] for c in chosen}
pool = [r for r in rows if r["k"] in (2, 3) and r["subset_id"] not in taken]
top = max(r["m"] for r in pool)
probe = min((c for c in pool if c["m"] == top), key=lambda c: int(c["subset_id"][1:]))
probe["_band"] = "anchor probe"
probe["_nov"] = min(dist(probe, s) for s in calib + chosen)
probe["_score"] = None
chosen.append(probe)

chosen.sort(key=lambda r: (r["k"], int(r["subset_id"][1:])))

out = []
for r in chosen:
    reasons = []
    if r["front_hits"] > 0:
        reasons.append("lies on the predicted Pareto frontier for %d of %d beta values in the sweep"
                       % (r["front_hits"], len(BETA_GRID)))
    else:
        reasons.append("interior of the predicted trade-off space; tests the surrogate away from the frontier")
    if 9 not in r["cats"]:
        reasons.append("excludes category 09, so m_S is not pinned at the global minimum")
    if r["_band"] == "anchor probe":
        reasons.append("RULE C off-frontier anchor probe: largest m_S (%.4f pp) in the 2-3 band outside "
                       "calibration; the only out-of-sample test of the minimum-anchor assumption" % r["m"])
    reasons.append("band %s; minimum combined distance to calibration and to the rest of validation = %.4f"
                   % (r["_band"], r["_nov"]))
    out.append(dict(
        subset_id=r["subset_id"], bitmask=r["bitmask"], categories=r["category_ids"],
        category_names=r["category_names"], size=r["k"], band=r["_band"],
        role=("off_frontier_anchor_probe" if r["_band"] == "anchor probe" else "optimizer_relevant"),
        m_S=round(r["m"], 6), sum_error_pp=round(r["sum_e"], 6), d_S=round(r["d"], 6),
        T_pred_tokens=r["tt"], T_pred_percent=round(r["tp"], 6),
        sd_atomic_error_pp=round(r["sd"], 6),
        pareto_frontier_hits=r["front_hits"], pareto_frontier_frequency=round(r["front_freq"], 6),
        min_distance_to_calibration=round(min(dist(r, c) for c in calib), 6),
        min_jaccard_to_calibration=round(min(jaccard(r["cats"], c["cats"]) for c in calib), 6),
        min_distance_to_other_validation=round(
            min(dist(r, o) for o in chosen if o is not r), 6),
        selection_score=(round(r["_score"], 6) if r["_score"] is not None else ""),
        quarantine="MUST NOT be used for fitting, model selection, tuning or active calibration",
        selection_reason="; ".join(reasons)))

# ---- validation --------------------------------------------------------------
fail = []
def require(c, m):
    if not c: fail.append(m); print("  [FAIL]", m)

require(len(out) == 6, "6 validation combinations, got %d" % len(out))
require(len(set(o["subset_id"] for o in out)) == 6, "no duplicates inside validation")
require(not (set(o["subset_id"] for o in out) & calib_ids),
        "validation is disjoint from the calibration batch")
require(len(set(o["size"] for o in out)) == 5, "five distinct cardinalities across six subsets")
require(sum(1 for o in out if o["role"] == "optimizer_relevant") == 5,
        "five optimizer-relevant subsets retained")
require(sum(1 for o in out if o["role"] == "off_frontier_anchor_probe") == 1,
        "exactly one off-frontier anchor probe")
require(max(o["m_S"] for o in out) > 20.0,
        "the anchor probe supplies a second, large m_S regime")
require(all(o["size"] >= 2 for o in out), "no singletons")
require(all(o["min_jaccard_to_calibration"] > 0 for o in out),
        "no validation subset repeats a calibration category set")
require(all(o["min_distance_to_other_validation"] > 0 for o in out), "internally distinct")
require(sum(1 for o in out if o["pareto_frontier_hits"] > 0) >= 2,
        "at least two validation subsets are optimizer-relevant")

cols = list(out[0].keys())
prop = NEW / "validation/proposals/qwen_final_validation_subsets.csv"
with prop.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(out)

meta = dict(
    experiment="qwen_combination_error_calibration",
    stage="STAGE 4 -- untouched final validation set PROPOSAL",
    generated_at=datetime.now(timezone.utc).isoformat(),
    status="PROPOSED AND QUARANTINED - NOT APPROVED, NOT MATERIALISED, NOT EXECUTED",
    n_proposed=len(out), n_optimizer_relevant=5, n_off_frontier_anchor_probe=1,
    n_calibration=len(calib_ids),
    candidate_pool=len(rows) - len(calib_ids) - 11,
    method=("one subset per cardinality band, scored 0.5 * Pareto frontier frequency + 0.5 * novelty; "
            "plus RULE C, one off-frontier probe at the largest m_S available in the 2-3 band"),
    frontier_is_degenerate_in_anchor=True,
    frontier_subsets_total=55, frontier_all_contain_category_09=True,
    frontier_distinct_m_S=[1.785714],
    beta_sweep=BETA_GRID,
    bounded_form="min(100, m_S + beta * d_S), identical to every later stage",
    frontier_sizes_by_beta=frontier_sizes,
    bands=[b for b, _ in BANDS],
    tie_break="lowest subset_id", randomness_used=False,
    source_features=str(FEATURES), source_features_sha256=sha256(FEATURES),
    calibration_source=str(CALIB), calibration_sha256=sha256(CALIB),
    quarantine_rule=("these five subsets are excluded from Stage 7 fitting, Stage 8 cross-validation, "
                     "Stage 9 adaptive calibration and Stage 10 model freezing; they are first measured "
                     "at Stage 11 against an already-frozen surrogate"),
    estimated_qwen_generations=len(out) * N_TASKS,
    estimated_generation_minutes=round(len(out) * N_TASKS * SECONDS_PER_TASK / 60.0, 1),
    no_datasets_materialised=True, no_qwen_execution=True,
    validation_failures=fail, result="PASS" if not fail else "FAIL")
(NEW / "validation/proposals/qwen_final_validation_subsets_metadata.json").write_text(json.dumps(meta, indent=2))

# ---- console -----------------------------------------------------------------
print("RESERVED UNTOUCHED FINAL VALIDATION SET -- %d combinations "
      "(5 optimizer-relevant + 1 off-frontier anchor probe)" % len(out))
print()
h = "%-7s %-4s %-30s %8s %9s %9s %8s %8s %7s %8s %-26s" % (
    "id", "|S|", "categories", "m_S", "sum_e", "d_S", "T_tok", "T_%", "front", "distCal", "role")
print(h); print("-" * len(h))
for o in out:
    print("%-7s %-4d %-30s %8.4f %9.4f %9.4f %8d %8.3f %4d/%-2d %8.4f %-26s" % (
        o["subset_id"], o["size"], o["categories"], o["m_S"], o["sum_error_pp"], o["d_S"],
        o["T_pred_tokens"], o["T_pred_percent"], o["pareto_frontier_hits"], len(BETA_GRID),
        o["min_distance_to_calibration"], o["role"]))
print("-" * len(h))
print()
print("cardinalities covered : %s" % sorted(o["size"] for o in out))
print("overlap with the 18 calibration subsets : %d" % len(set(o["subset_id"] for o in out) & calib_ids))
print("min Jaccard to any calibration subset   : %.4f" % min(o["min_jaccard_to_calibration"] for o in out))
print("optimizer-relevant (on the frontier for at least one beta) : %d of %d"
      % (sum(1 for o in out if o["pareto_frontier_hits"] > 0), len(out)))
print()
print("predicted Pareto frontier size across the beta sweep:")
print("   " + "  ".join("b=%.2f:%d" % (b, frontier_sizes[b]) for b in BETA_GRID[::4]))
print()
for o in out:
    print("  %-6s |S|=%-2d %-30s" % (o["subset_id"], o["size"], o["categories"]))
    print("         %s" % o["selection_reason"])
print()
print("ESTIMATED COST: %d subsets x %d tasks = %d Qwen generations (~%.1f min)"
      % (len(out), N_TASKS, len(out) * N_TASKS, len(out) * N_TASKS * SECONDS_PER_TASK / 60.0))
print("distinct m_S regimes tested by validation: %s" % sorted(set(o["m_S"] for o in out)))
print("RUNNING TOTAL if both batches approved: %d subsets, %d generations"
      % (18 + len(out), (18 + len(out)) * N_TASKS))
print()
print("STAGE 4:", meta["result"], " failures:", len(fail))
print("STATUS  : PROPOSAL ONLY - quarantined, nothing materialised, nothing executed")
sys.exit(0 if not fail else 1)
