#!/usr/bin/env python3
"""
Build an 11x11 matrix whose every off-diagonal cell comes from the min-anchored
formula alone, at a fixed beta:

    E_beta({i,j}) = min(e_i,e_j) + beta * [ e_i + e_j - min(e_i,e_j) ]

with beta = 0.5. Nothing is measured and nothing is regressed here: this is the
formula evaluated on the eleven single-category errors. The diagonal keeps e_i.
"""
import csv, itertools, json
P = "/ourdisk/hpc/synergy/research6302/dont_archive/qwen_pair35_regression"
BETA = 0.5
cats = {r["category_id"]: float(r["e_i"])
        for r in csv.DictReader(open(P + "/manifests/single_category_errors.csv"))}
ids = sorted(cats)
assert len(ids) == 11


def E(i, j, beta=BETA):
    a, b = cats[i], cats[j]
    m = min(a, b)
    return m + beta * (a + b - m)


rows = []
for i, j in itertools.combinations(ids, 2):
    a, b = cats[i], cats[j]
    m = min(a, b)
    rows.append({"pair_id": "%s+%s" % (i, j), "category_i": i, "category_j": j,
                 "e_i": a, "e_j": b, "min_e": m, "max_e": max(a, b),
                 "sum_e": a + b, "beta": BETA, "E_beta": E(i, j)})
assert len(rows) == 55
with open(P + "/predictions/qwen_beta050_pair_errors.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

M = {i: {i: cats[i]} for i in ids}
for r in rows:
    M[r["category_i"]][r["category_j"]] = M[r["category_j"]][r["category_i"]] = r["E_beta"]
for i in ids:
    for j in ids:
        assert abs(M[i][j] - M[j][i]) < 1e-12
with open(P + "/predictions/qwen_11x11_beta050_matrix.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["category"] + ids)
    for i in ids:
        w.writerow([i] + ["%.6f" % M[i][j] for j in ids])

tr = {r["pair_id"]: float(r["actual_pair_error"]) for r in
      csv.DictReader(open(P + "/regression/simple_linear_regression_training_21.csv"))}
d = [E(*p.split("+")) - tr[p] for p in tr]
mae = sum(abs(v) for v in d) / len(d)
rmse = (sum(v * v for v in d) / len(d)) ** 0.5
json.dump({"beta": BETA,
           "formula": "E_beta = min(e_i,e_j) + beta*[e_i+e_j-min(e_i,e_j)]",
           "equivalent_form": "min(e_i,e_j) + beta*max(e_i,e_j)",
           "cells": 55, "all_from_formula": True, "measured_used": 0,
           "vs_21_measured": {"n": len(d), "mae_pp": mae, "rmse_pp": rmse,
                              "mean_signed_pp": sum(d) / len(d),
                              "max_abs_pp": max(abs(v) for v in d)}},
          open(P + "/predictions/qwen_beta050_metadata.json", "w"), indent=2)

print("beta = %.1f    E = min(e_i,e_j) + %.1f * max(e_i,e_j)" % (BETA, BETA))
print("range %.4f .. %.4f pp" % (min(r["E_beta"] for r in rows), max(r["E_beta"] for r in rows)))
print()
hdr = "      " + "".join("%8s" % j for j in ids)
print(hdr); print("-" * len(hdr))
for i in ids:
    print("  %s  " % i + "".join("%8.2f" % M[i][j] for j in ids))
print()
print("against the 21 executed pairs: MAE %.4f pp  RMSE %.4f pp  mean signed %+.4f pp  max |diff| %.4f pp"
      % (mae, rmse, sum(d) / len(d), max(abs(v) for v in d)))
