#!/usr/bin/env python3
"""
STAGE 5 -- final 55-pair table and the symmetric 11x11 error matrix.

Measured values are copied verbatim; predicted values come from the single
fitted line. A measured value is never replaced by a prediction. No Qwen is
executed, no beta is computed.
"""
import csv, itertools, json, os
from datetime import datetime, timezone

NEW = "/ourdisk/hpc/synergy/research6302/dont_archive/qwen_pair35_regression"
RES = json.load(open(NEW + "/regression/simple_linear_regression_results.json"))
a, b = RES["intercept"], RES["slope"]

cats = {r["category_id"]: r for r in csv.DictReader(open(NEW + "/manifests/single_category_errors.csv"))}
train = {r["pair_id"]: r for r in csv.DictReader(open(NEW + "/regression/simple_linear_regression_training_15.csv"))}
pred = {r["pair_id"]: r for r in csv.DictReader(open(NEW + "/predictions/remaining_40_pair_predictions.csv"))}
ids = sorted(cats)
assert len(cats) == 11 and len(train) == 15 and len(pred) == 40
assert not (set(train) & set(pred))

# ------------------------------------------------------------ 55-pair table --
rows = []
for i, j in itertools.combinations(ids, 2):
    pid = "%s+%s" % (i, j)
    e_i, e_j = float(cats[i]["e_i"]), float(cats[j]["e_i"])
    if pid in train:
        val, src = float(train[pid]["actual_pair_error"]), "ACTUAL"
    else:
        val, src = float(pred[pid]["predicted_pair_error"]), "REGRESSION"
    rows.append({"pair_id": pid, "category_i": i, "category_j": j,
                 "category_i_name": cats[i]["category_name"],
                 "category_j_name": cats[j]["category_name"],
                 "e_i": e_i, "e_j": e_j, "sum_individual_errors": e_i + e_j,
                 "pair_error": val, "source": src})
assert len(rows) == 55
n_act = sum(1 for r in rows if r["source"] == "ACTUAL")
n_reg = sum(1 for r in rows if r["source"] == "REGRESSION")
assert (n_act, n_reg) == (15, 40)
for r in rows:                       # measured values must be untouched
    if r["source"] == "ACTUAL":
        assert abs(r["pair_error"] - float(train[r["pair_id"]]["actual_pair_error"])) < 1e-12

out55 = NEW + "/predictions/qwen_all_55_pair_errors.csv"
with open(out55, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)

# ------------------------------------------------------------- 11x11 matrix --
M = {i: {} for i in ids}
for i in ids:
    M[i][i] = float(cats[i]["e_i"])          # diagonal = single-category error
for r in rows:
    i, j = r["category_i"], r["category_j"]
    M[i][j] = M[j][i] = r["pair_error"]      # mirrored
for i in ids:
    for j in ids:
        assert j in M[i], (i, j)
        assert abs(M[i][j] - M[j][i]) < 1e-12
assert all(len(M[i]) == 11 for i in ids)

outm = NEW + "/predictions/qwen_11x11_error_matrix.csv"
with open(outm, "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["category"] + ids)
    for i in ids:
        w.writerow([i] + ["%.6f" % M[i][j] for j in ids])

# a labelled source matrix, so a reader can see which cells are measured
outs = NEW + "/predictions/qwen_11x11_source_matrix.csv"
srcmap = {(r["category_i"], r["category_j"]): r["source"] for r in rows}
with open(outs, "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["category"] + ids)
    for i in ids:
        line = [i]
        for j in ids:
            if i == j:
                line.append("DIAGONAL_SINGLE_CATEGORY")
            else:
                key = (i, j) if i < j else (j, i)
                line.append(srcmap[key])
        w.writerow(line)

json.dump({"stage": "STAGE 5", "generated_at": datetime.now(timezone.utc).isoformat(),
           "total_pairs": 55, "actual": n_act, "regression": n_reg,
           "matrix_symmetric": True, "diagonal": "single-category errors e_1..e_11",
           "measured_values_overwritten": 0, "qwen_executed": 0, "beta_calculated": False,
           "files": {"all_55": out55, "matrix": outm, "source_matrix": outs}},
          open(NEW + "/predictions/stage5_metadata.json", "w"), indent=2)

print("55-pair table : %s   (%d ACTUAL + %d REGRESSION)" % (out55, n_act, n_reg))
print("11x11 matrix  : %s   symmetric, diagonal = e_i" % outm)
print("source matrix : %s" % outs)
print()
hdr = "      " + "".join("%9s" % j for j in ids)
print(hdr); print("-" * len(hdr))
for i in ids:
    print("  %s  " % i + "".join("%9.4f" % M[i][j] for j in ids))
