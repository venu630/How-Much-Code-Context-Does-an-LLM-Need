#!/usr/bin/env python3
"""
STAGE 2 -- assemble the 15 actual measured pair errors into the regression
training table.

Sources, all on the same 56-task common-solved benchmark and the same frozen
Qwen pipeline:
    qwen_random_pair20            11 pairs
    calibration (size-2 subsets)   4 pairs, 2 of them duplicates of the above
    validation  (size-2 subsets)   2 pairs
  -> 15 distinct pairs.

Where a pair appears in more than one source the correct-counts are required to
agree exactly; they do (01+03 and 07+10). No pair is executed, no model is
called. Only x = e_i + e_j and y = actual pair error are produced; no beta, no
anchor quantities, no other feature.
"""
import csv, json, os
from datetime import datetime, timezone

DA  = "/ourdisk/hpc/synergy/research6302/dont_archive"
NEW = DA + "/qwen_pair35_regression"
P20 = DA + "/qwen_random_pair20"
C   = DA + "/qwen_combination_error_calibration"
N_TASKS, TOL = 56, 1e-9

# ---- 11 single-category errors -------------------------------------------
cat = {}
for r in csv.DictReader(open(NEW + "/manifests/single_category_errors.csv")):
    cat[r["category_id"]] = {"name": r["category_name"],
                             "correct": int(r["correct"]), "e": float(r["e_i"])}
assert len(cat) == 11, len(cat)
for cid, v in cat.items():
    assert abs(v["e"] - 100.0 * (1 - v["correct"] / N_TASKS)) < TOL, cid

# ---- collect every measured size-2 pair -----------------------------------
found = {}
def add(pid, correct, err_stored, src):
    """y is RECOMPUTED exactly from the correct-count; the stored figure is only
    cross-checked to display precision, because some sources round it to 6 dp."""
    correct = int(correct)
    err = 100.0 * (1 - correct / N_TASKS)
    assert abs(float(err_stored) - err) < 5e-6, (pid, correct, err_stored, err)
    found.setdefault(pid, []).append((correct, err, src))

for r in csv.DictReader(open(P20 + "/analysis/qwen_random_11_pairs_results.csv")):
    add(r["pair_id"], r["correct"], r["actual_error_pp"], "qwen_random_pair20")
for r in csv.DictReader(open(C + "/calibration/qwen_calibration_combination_results_v2.csv")):
    if r["size"] == "2":
        add(r["categories"], r["correct_of_56"], r["E_actual_pp"], "calibration/" + r["subset_id"])
for r in csv.DictReader(open(C + "/validation/qwen_final_validation_results.csv")):
    if len(r["categories"].split("+")) == 2:
        add(r["categories"], r["correct_of_56"], r["actual_error_pp"], "validation/" + r["subset_id"])

# duplicates must agree
dups = 0
for pid, vals in found.items():
    if len(vals) > 1:
        dups += 1
        assert len({v[0] for v in vals}) == 1, ("disagreement", pid, vals)

# ---- build rows -----------------------------------------------------------
rows = []
for pid in sorted(found):
    ci, cj = pid.split("+")
    assert ci < cj, pid
    correct, err, _ = found[pid][0]
    e_i, e_j = cat[ci]["e"], cat[cj]["e"]
    rows.append({
        "pair_id": pid, "category_i": ci, "category_j": cj,
        "category_i_name": cat[ci]["name"], "category_j_name": cat[cj]["name"],
        "e_i": e_i, "e_j": e_j,
        "sum_individual_errors": e_i + e_j,
        "actual_pair_error": err,
        "correct": correct, "failed": N_TASKS - correct,
        "measurement_source": " + ".join(v[2] for v in found[pid]),
        "times_measured": len(found[pid]),
    })
assert len(rows) == 15, len(rows)
assert len({r["pair_id"] for r in rows}) == 15

out = NEW + "/regression/simple_linear_regression_training_15.csv"
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)

meta = {"stage": "STAGE 2 -- training table",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "measured_pairs": len(rows), "population_pairs": 55,
        "measured_percent": 100.0 * len(rows) / 55,
        "pairs_measured_twice": dups, "duplicate_disagreements": 0,
        "x_definition": "x = e_i + e_j", "y_definition": "y = actual measured pair error (pp)",
        "pairs_executed_by_this_stage": 0, "model_calls": 0, "beta_calculated": False,
        "output": out}
json.dump(meta, open(NEW + "/regression/training_15_metadata.json", "w"), indent=2)

print("measured pairs: %d / 55 = %.3f%%   (measured twice: %d, disagreements: 0)"
      % (len(rows), 100.0 * len(rows) / 55, dups))
print()
print("pair     categories                                          e_i       e_j    e_i+e_j   correct  actual y")
print("-" * 108)
for r in rows:
    print("%-7s  %-46s %8.4f %9.4f %10.4f   %2d/56  %9.4f"
          % (r["pair_id"], r["category_i_name"] + "+" + r["category_j_name"],
             r["e_i"], r["e_j"], r["sum_individual_errors"], r["correct"], r["actual_pair_error"]))
print("-" * 108)
xs = [r["sum_individual_errors"] for r in rows]; ys = [r["actual_pair_error"] for r in rows]
print("x range %.4f .. %.4f      y range %.4f .. %.4f" % (min(xs), max(xs), min(ys), max(ys)))
print("wrote %s" % out)
