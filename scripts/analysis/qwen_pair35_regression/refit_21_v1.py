#!/usr/bin/env python3
"""
Refit on all 21 executed pairs (15 earlier + 6 from the out-of-sample check) and
estimate the remaining 34. Same model, same logic:  e_hat = a + b (e_i + e_j).

No Qwen execution: every one of the 21 was already run. Outputs are written as
*_21 / *_34 so the earlier 15/40 artifacts remain intact on disk.
"""
import csv, itertools, json, os
from datetime import datetime, timezone
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

P = "/ourdisk/hpc/synergy/research6302/dont_archive/qwen_pair35_regression"
V = P + "/validation6"
N_TASKS = 56; TOL = 1e-9

cats = {r["category_id"]: r for r in csv.DictReader(open(P + "/manifests/single_category_errors.csv"))}
ids = sorted(cats)
assert len(cats) == 11

# ---- 21 measured -----------------------------------------------------------
rows = []
for r in csv.DictReader(open(P + "/regression/simple_linear_regression_training_15.csv")):
    rows.append({"pair_id": r["pair_id"], "correct": int(r["correct"]), "batch": "prior_15"})
for r in csv.DictReader(open(V + "/analysis/validation_6_pairs_results.csv")):
    rows.append({"pair_id": r["pair_id"], "correct": int(r["correct"]), "batch": "validation_6"})
assert len(rows) == 21, len(rows)
assert len({r["pair_id"] for r in rows}) == 21, "duplicate pair across batches"

train = []
for r in sorted(rows, key=lambda q: q["pair_id"]):
    ci, cj = r["pair_id"].split("+")
    e_i, e_j = float(cats[ci]["e_i"]), float(cats[cj]["e_i"])
    y = 100.0 * (1 - r["correct"] / N_TASKS)
    train.append({"pair_id": r["pair_id"], "category_i": ci, "category_j": cj,
                  "category_i_name": cats[ci]["category_name"], "category_j_name": cats[cj]["category_name"],
                  "e_i": e_i, "e_j": e_j, "sum_individual_errors": e_i + e_j,
                  "actual_pair_error": y, "correct": r["correct"],
                  "failed": N_TASKS - r["correct"], "batch": r["batch"]})
out_tr = P + "/regression/simple_linear_regression_training_21.csv"
with open(out_tr, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(train[0].keys())); w.writeheader(); w.writerows(train)

# ---- fit -------------------------------------------------------------------
X = np.array([[t["sum_individual_errors"]] for t in train])
y = np.array([t["actual_pair_error"] for t in train])
m = LinearRegression().fit(X, y)
a, b = float(m.intercept_), float(m.coef_[0])
pred = m.predict(X)
r2 = float(r2_score(y, pred)); mae = float(mean_absolute_error(y, pred))
rmse = float(np.sqrt(mean_squared_error(y, pred)))
xx = X.ravel()
bb = float(((xx - xx.mean()) * (y - y.mean())).sum() / ((xx - xx.mean()) ** 2).sum())
assert abs(bb - b) < 1e-9 and abs((y.mean() - bb * xx.mean()) - a) < 1e-9

res = {"model": "simple linear regression (OLS)", "library": "sklearn.linear_model.LinearRegression",
       "generated_at": datetime.now(timezone.utc).isoformat(),
       "equation": "predicted_pair_error = %.6f + %.6f * (e_i + e_j)" % (a, b),
       "n_training_pairs": len(train), "training_percent_of_population": 100.0 * len(train) / 55,
       "training_pair_ids": [t["pair_id"] for t in train],
       "intercept": a, "slope": b, "r_squared": r2, "mae": mae, "rmse": rmse,
       "closed_form_crosscheck_agrees": True, "models_fitted": 1,
       "qwen_generations_this_step": 0, "beta_calculated": False,
       "previous_fit_15": {"intercept": -0.246891, "slope": 0.899239,
                           "r_squared": 0.925491, "mae": 5.327782, "rmse": 5.968950}}
json.dump(res, open(P + "/regression/simple_linear_regression_results_21.json", "w"), indent=2)

# ---- plot ------------------------------------------------------------------
xs = np.linspace(0, 95, 200)
fig, ax = plt.subplots(figsize=(7.2, 5.4), dpi=160)
ax.plot(xs, a + b * xs, "-", color="#1f4e79", lw=2,
        label="fit:  $\\hat{e}_{ij} = %.4f %+.4f\\,(e_i+e_j)$" % (a, b))
ax.scatter(xx, y, s=52, color="#c0392b", zorder=3, edgecolor="white", linewidth=0.8,
           label="actual measured pairs (21)")
for xi, yi in zip(xx, y):
    ax.plot([xi, xi], [yi, a + b * xi], color="#999999", lw=0.8, zorder=2)
ax.set_xlabel("$e_i + e_j$  (sum of individual category errors, pp)")
ax.set_ylabel("actual two-category error (pp)")
ax.set_title("Qwen two-category pair error vs. sum of individual errors (n=21)\n"
             "$R^2 = %.4f$,  MAE $= %.3f$ pp,  RMSE $= %.3f$ pp" % (r2, mae, rmse), fontsize=11)
ax.set_xlim(0, 95); ax.set_ylim(0, 95); ax.grid(alpha=0.25, linewidth=0.6)
ax.legend(loc="upper left", fontsize=9, framealpha=0.95)
fig.tight_layout(); fig.savefig(P + "/regression/simple_linear_regression_plot_21.png"); plt.close(fig)

# ---- predict the rest ------------------------------------------------------
tset = {t["pair_id"] for t in train}
allp = ["%s+%s" % (i, j) for i, j in itertools.combinations(ids, 2)]
assert len(allp) == 55
pr = []
for pid in allp:
    if pid in tset: continue
    ci, cj = pid.split("+")
    e_i, e_j = float(cats[ci]["e_i"]), float(cats[cj]["e_i"])
    s = e_i + e_j
    pr.append({"pair_id": pid, "category_i": ci, "category_j": cj,
               "category_i_name": cats[ci]["category_name"], "category_j_name": cats[cj]["category_name"],
               "e_i": e_i, "e_j": e_j, "sum_individual_errors": s, "predicted_pair_error": a + b * s})
assert len(pr) == 34, len(pr)
with open(P + "/predictions/remaining_34_pair_predictions.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(pr[0].keys())); w.writeheader(); w.writerows(pr)

# ---- 55 table + matrix -----------------------------------------------------
tmap = {t["pair_id"]: t for t in train}; pmap = {q["pair_id"]: q for q in pr}
allrows = []
for i, j in itertools.combinations(ids, 2):
    pid = "%s+%s" % (i, j)
    e_i, e_j = float(cats[i]["e_i"]), float(cats[j]["e_i"])
    if pid in tmap:
        val, src = tmap[pid]["actual_pair_error"], "ACTUAL"
    else:
        val, src = pmap[pid]["predicted_pair_error"], "REGRESSION"
    allrows.append({"pair_id": pid, "category_i": i, "category_j": j,
                    "category_i_name": cats[i]["category_name"], "category_j_name": cats[j]["category_name"],
                    "e_i": e_i, "e_j": e_j, "sum_individual_errors": e_i + e_j,
                    "pair_error": val, "source": src})
na = sum(1 for r in allrows if r["source"] == "ACTUAL")
assert len(allrows) == 55 and na == 21 and len(allrows) - na == 34
for r in allrows:
    if r["source"] == "ACTUAL":
        assert abs(r["pair_error"] - tmap[r["pair_id"]]["actual_pair_error"]) < TOL
with open(P + "/predictions/qwen_all_55_pair_errors_21.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(allrows[0].keys())); w.writeheader(); w.writerows(allrows)

M = {i: {i: float(cats[i]["e_i"])} for i in ids}
srcm = {(r["category_i"], r["category_j"]): r["source"] for r in allrows}
for r in allrows:
    i, j = r["category_i"], r["category_j"]
    M[i][j] = M[j][i] = r["pair_error"]
for i in ids:
    for j in ids: assert abs(M[i][j] - M[j][i]) < TOL
with open(P + "/predictions/qwen_11x11_error_matrix_21.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["category"] + ids)
    for i in ids: w.writerow([i] + ["%.6f" % M[i][j] for j in ids])
with open(P + "/predictions/qwen_11x11_source_matrix_21.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["category"] + ids)
    for i in ids:
        line = [i]
        for j in ids:
            line.append("DIAGONAL_SINGLE_CATEGORY" if i == j
                        else srcm[(i, j) if i < j else (j, i)])
        w.writerow(line)

print("TRAINING: %d pairs (%.3f%% of 55)   [15 prior + 6 validation]" % (len(train), 100.0 * len(train) / 55))
print("EQUATION: predicted_pair_error = %.6f + %.6f x (e_i + e_j)" % (a, b))
print("  intercept %.6f | slope %.6f | R2 %.6f | MAE %.6f pp | RMSE %.6f pp" % (a, b, r2, mae, rmse))
print("  MAE %.2f tasks | RMSE %.2f tasks" % (mae / (100 / 56), rmse / (100 / 56)))
print()
print("PREVIOUS 15-pair fit: a=-0.246891 b=0.899239 R2=0.925491 MAE=5.3278 RMSE=5.9690")
print()
print("55 = %d ACTUAL + %d REGRESSION" % (na, 55 - na))
pv = [q["predicted_pair_error"] for q in pr]
print("34 predictions range %.4f .. %.4f pp (outside [0,100]: %d)"
      % (min(pv), max(pv), sum(1 for v in pv if v < 0 or v > 100)))
