#!/usr/bin/env python3
"""
STAGE 2 -- enumerate the complete subset feature space.  [v2, corrected token basis]

All 2^11 = 2048 subsets of the 11 atomic categories, including the empty set.

v2 CHANGE -- TOKEN BASIS ONLY.  The released single-category token experiment
used masked.py as the baseline while measuring the ablated side on the fenced
code inside the prompt.  The two differ on 42 of 56 tasks, by 52 tokens in
total, so every released t_i was inflated by that same constant (see
audits/stage5_token_baseline_audit_v1.json).  Summing t_i over a subset
multiplies the inflation by |S| while a measured combination carries it once,
which would inject a spurious -52*(|S|-1) bias into every additivity residual
and into every token constraint.  v2 therefore reads t_i from the corrected
table, whose baseline is the model-facing prompt-visible text (54924 tokens).
Errors e_i are untouched: this changes no error, no m_S and no d_S.
Every quantity here is a deterministic function of the Stage 1 atomic table.

  NO Qwen execution.
  NO dataset materialisation.
  NO learned combination error is assigned at this stage.

Per nonempty subset S
  subset_id            canonical zero-padded index, equal to the 11-bit mask
  bitmask              11-character string, position i-1 is category i
  category_ids         "03+07+09"
  category_names       "function_class_signatures+return_control_transfer+comments"
  cardinality          |S|
  m_S                  min_{i in S} e_i
  sum_error_pp         sum_{i in S} e_i
  d_S                  sum_error_pp - m_S
  T_pred_tokens        sum_{i in S} t_i          (additive approximation)
  T_pred_percent       100 * T_pred_tokens / 54976
  min/max/mean/var/range of the constituent e_i
  argmin/argmax category of e_i

The empty subset is recorded with error 0 and token reduction 0.

Read-only. No model call, no benchmark execution, no test execution.
"""
import csv, hashlib, json, statistics, sys
from datetime import datetime, timezone
from itertools import combinations
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
NEW = DA / "qwen_combination_error_calibration"
ATOMIC = NEW / "atomic/qwen_atomic_metrics_token_corrected_v2.csv"

N_CATS = 11
N_TASKS = 56

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

# errors come from the Stage 1 table; tokens from the corrected-basis table
err_rows = json.loads((NEW / "atomic/qwen_atomic_metrics.json").read_text())
tok_rows = list(csv.DictReader(ATOMIC.open()))
assert len(err_rows) == N_CATS and len(tok_rows) == N_CATS
E = {r["category_number"]: r["error_pp"] for r in err_rows}
NAME = {r["category_number"]: r["category_name"] for r in err_rows}
T = {int(r["category_number"]): int(r["t_i_corrected"]) for r in tok_rows}
TNAME = {int(r["category_number"]): r["category_name"] for r in tok_rows}
assert NAME == TNAME, "error and token tables disagree on category names"
BASELINE = int(tok_rows[0]["baseline_tokens_corrected"])
assert len(set(int(r["baseline_tokens_corrected"]) for r in tok_rows)) == 1
assert BASELINE == 54924, "unexpected corrected baseline"

fail = []
def require(c, m):
    if not c:
        fail.append(m); print("  [FAIL]", m)

out = []
for mask in range(1 << N_CATS):
    cats = [i for i in range(1, N_CATS + 1) if mask >> (i - 1) & 1]
    k = len(cats)
    bits = "".join("1" if mask >> (i - 1) & 1 else "0" for i in range(1, N_CATS + 1))
    if k == 0:
        out.append(dict(
            subset_id="S0000", bitmask=bits, category_ids="", category_names="",
            cardinality=0, m_S=0.0, sum_error_pp=0.0, d_S=0.0,
            T_pred_tokens=0, T_pred_percent=0.0,
            min_atomic_error_pp=0.0, max_atomic_error_pp=0.0,
            mean_atomic_error_pp=0.0, var_atomic_error_pp=0.0,
            range_atomic_error_pp=0.0,
            argmin_category=0, argmax_category=0,
            is_empty=True))
        continue
    es = [E[i] for i in cats]
    ts = [T[i] for i in cats]
    m = min(es)
    s = sum(es)
    tp = sum(ts)
    out.append(dict(
        subset_id="S%04d" % mask,
        bitmask=bits,
        category_ids="+".join("%02d" % i for i in cats),
        category_names="+".join(NAME[i] for i in cats),
        cardinality=k,
        m_S=round(m, 6),
        sum_error_pp=round(s, 6),
        d_S=round(s - m, 6),
        T_pred_tokens=tp,
        T_pred_percent=round(100.0 * tp / BASELINE, 6),
        min_atomic_error_pp=round(m, 6),
        max_atomic_error_pp=round(max(es), 6),
        mean_atomic_error_pp=round(s / k, 6),
        var_atomic_error_pp=round(statistics.pvariance(es) if k > 1 else 0.0, 6),
        range_atomic_error_pp=round(max(es) - m, 6),
        argmin_category=min(cats, key=lambda i: (E[i], i)),
        argmax_category=max(cats, key=lambda i: (E[i], -i)),
        is_empty=False))

# ---------------- validation ------------------------------------------------
require(len(out) == 2048, "2048 subsets enumerated, got %d" % len(out))
require(len(set(r["subset_id"] for r in out)) == 2048, "subset ids unique")
require(len(set(r["bitmask"] for r in out)) == 2048, "bitmasks unique")
require(sum(1 for r in out if r["is_empty"]) == 1, "exactly one empty subset")
require(sum(1 for r in out if not r["is_empty"]) == 2047, "2047 nonempty subsets")

from math import comb
for k in range(0, 12):
    n = sum(1 for r in out if r["cardinality"] == k)
    require(n == comb(11, k), "cardinality %d count is C(11,%d)=%d, got %d" % (k, k, comb(11, k), n))

# singletons must reproduce the atomic table exactly
for i in range(1, 12):
    r = next(x for x in out if x["cardinality"] == 1 and x["category_ids"] == "%02d" % i)
    require(abs(r["m_S"] - E[i]) < 1e-9, "singleton %02d m_S == e_i" % i)
    require(abs(r["d_S"]) < 1e-9, "singleton %02d has d_S == 0" % i)
    require(r["T_pred_tokens"] == T[i], "singleton %02d token reduction == t_i" % i)

full = next(x for x in out if x["cardinality"] == 11)
require(abs(full["sum_error_pp"] - sum(E.values())) < 1e-6, "full subset sum matches Sigma e_i")
require(full["T_pred_tokens"] == sum(T.values()), "full subset tokens match Sigma t_i")
require(all(r["d_S"] >= -1e-9 for r in out), "d_S is never negative")
require(all(r["d_S"] == 0 for r in out if r["cardinality"] <= 1),
        "d_S == 0 exactly for cardinality 0 and 1")
n_d0 = sum(1 for r in out if r["cardinality"] >= 2 and abs(r["d_S"]) < 1e-9)
require(n_d0 == 0, "no cardinality>=2 subset has d_S == 0 (else beta undefined there)")

out_csv = NEW / "subset_space/qwen_all_subset_features_v2.csv"
cols = list(out[0].keys())
with out_csv.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(out)

meta = dict(
    experiment="qwen_combination_error_calibration",
    stage="STAGE 2 v2 -- complete subset feature space, corrected token basis",
    generated_at=datetime.now(timezone.utc).isoformat(),
    n_categories=N_CATS, n_subsets=len(out),
    n_nonempty=2047, n_empty=1,
    baseline_tokens=BASELINE, n_tasks=N_TASKS,
    atomic_source=str(ATOMIC), atomic_sha256=sha256(ATOMIC),
    token_basis="corrected: prompt-visible baseline 54924 tokens",
    error_source=str(NEW / "atomic/qwen_atomic_metrics.json"),
    definitions=dict(
        m_S="min_{i in S} e_i",
        sum_error_pp="sum_{i in S} e_i",
        d_S="sum_error_pp - m_S",
        T_pred_tokens="sum_{i in S} t_i (additive approximation, to be tested empirically)",
        T_pred_percent="100 * T_pred_tokens / baseline_tokens",
        var_atomic_error_pp="population variance of the constituent e_i",
        empty_subset="error 0, token reduction 0",
        no_learned_error_assigned=True,
        no_datasets_materialised=True,
        no_qwen_execution=True),
    cardinality_counts={str(k): sum(1 for r in out if r["cardinality"] == k) for k in range(12)},
    validation_failures=fail,
    result="PASS" if not fail else "FAIL")
(NEW / "subset_space/qwen_all_subset_features_v2_metadata.json").write_text(json.dumps(meta, indent=2))

# ---------------- console summary -------------------------------------------
print("subsets enumerated: %d  (nonempty %d, empty %d)" % (len(out), 2047, 1))
print()
print("%3s %7s %10s %10s %10s %10s %10s %10s %10s" %
      ("|S|", "count", "min m_S", "max m_S", "min d_S", "max d_S", "min T%", "max T%", "mean T%"))
print("-" * 92)
for k in range(0, 12):
    g = [r for r in out if r["cardinality"] == k]
    print("%3d %7d %10.4f %10.4f %10.4f %10.4f %10.4f %10.4f %10.4f" % (
        k, len(g), min(r["m_S"] for r in g), max(r["m_S"] for r in g),
        min(r["d_S"] for r in g), max(r["d_S"] for r in g),
        min(r["T_pred_percent"] for r in g), max(r["T_pred_percent"] for r in g),
        sum(r["T_pred_percent"] for r in g) / len(g)))
print("-" * 92)
ne = [r for r in out if not r["is_empty"]]
print("d_S == 0 among nonempty subsets: %d (all are singletons -> beta undefined there)"
      % sum(1 for r in ne if abs(r["d_S"]) < 1e-9))
print("distinct m_S values: %d   distinct d_S values: %d   distinct T_pred: %d"
      % (len(set(r["m_S"] for r in ne)), len(set(r["d_S"] for r in ne)),
         len(set(r["T_pred_tokens"] for r in ne))))
print()
print("STAGE 2:", meta["result"], " failures:", len(fail))
sys.exit(0 if not fail else 1)
