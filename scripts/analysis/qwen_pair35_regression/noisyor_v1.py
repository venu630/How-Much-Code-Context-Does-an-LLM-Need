#!/usr/bin/env python3
"""
Noisy-OR regression on the 21 executed pairs; estimate the remaining 34; build
the complete 11x11 matrix.

    noisyOR_ij = 100 * [ 1 - (1 - e_i/100)(1 - e_j/100) ]  =  e_i + e_j - e_i*e_j/100
    e_hat_ij   = a + b * noisyOR_ij        (ordinary least squares)

One model, two parameters, same count as the linear fit of Section 10. No Qwen
execution: all 21 were already run.
"""
import csv, itertools, json
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

P = "/ourdisk/hpc/synergy/research6302/dont_archive/qwen_pair35_regression"
N_TASKS, TOL = 56, 1e-9
cats = {r["category_id"]: r for r in csv.DictReader(open(P + "/manifests/single_category_errors.csv"))}
ids = sorted(cats); E = {k: float(v["e_i"]) for k, v in cats.items()}
assert len(ids) == 11

nor = lambda a, b: a + b - a * b / 100.0

TR = list(csv.DictReader(open(P + "/regression/simple_linear_regression_training_21.csv")))
assert len(TR) == 21
rows = []
for r in sorted(TR, key=lambda q: q["pair_id"]):
    i, j = r["pair_id"].split("+")
    a_, b_ = E[i], E[j]
    y = 100.0 * (1 - int(r["correct"]) / N_TASKS)
    assert abs(y - float(r["actual_pair_error"])) < TOL
    rows.append({"pair_id": r["pair_id"], "category_i": i, "category_j": j,
                 "category_i_name": cats[i]["category_name"], "category_j_name": cats[j]["category_name"],
                 "e_i": a_, "e_j": b_, "sum_individual_errors": a_ + b_,
                 "overlap_correction": a_ * b_ / 100.0, "noisy_or": nor(a_, b_),
                 "actual_pair_error": y, "correct": int(r["correct"]),
                 "failed": N_TASKS - int(r["correct"]), "batch": r["batch"]})
with open(P + "/regression/noisyor_training_21.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

X = np.array([[r["noisy_or"]] for r in rows]); y = np.array([r["actual_pair_error"] for r in rows])
m = LinearRegression().fit(X, y); a, b = float(m.intercept_), float(m.coef_[0])
pred = m.predict(X)
r2 = float(r2_score(y, pred)); mae = float(mean_absolute_error(y, pred))
rmse = float(np.sqrt(mean_squared_error(y, pred)))
xx = X.ravel()
bb = float(((xx - xx.mean()) * (y - y.mean())).sum() / ((xx - xx.mean()) ** 2).sum())
assert abs(bb - b) < 1e-9 and abs((y.mean() - bb * xx.mean()) - a) < 1e-9
n = len(y)
lo = np.empty(n)
for k in range(n):
    msk = np.ones(n, bool); msk[k] = False
    mk = LinearRegression().fit(X[msk], y[msk]); lo[k] = mk.predict(X[k:k + 1])[0]
lr = y - lo
loo_mae, loo_rmse = float(np.abs(lr).mean()), float(np.sqrt((lr ** 2).mean()))

res = {"model": "noisy-OR regression (OLS on the noisy-OR predictor)",
       "predictor": "noisyOR = e_i + e_j - e_i*e_j/100",
       "equation": "predicted_pair_error = %.6f + %.6f * noisyOR" % (a, b),
       "n_training_pairs": n, "training_percent_of_population": 100.0 * n / 55,
       "intercept": a, "slope": b, "r_squared": r2, "mae": mae, "rmse": rmse,
       "loocv_mae": loo_mae, "loocv_rmse": loo_rmse,
       "closed_form_crosscheck_agrees": True, "models_fitted": 1,
       "qwen_generations_this_step": 0,
       "linear_model_section10": {"intercept": -0.837058, "slope": 0.916483,
                                  "r_squared": 0.930244, "mae": 4.809428, "rmse": 5.643249,
                                  "loocv_mae": 5.470, "loocv_rmse": 6.631}}
json.dump(res, open(P + "/regression/noisyor_results_21.json", "w"), indent=2)
with open(P + "/regression/noisyor_validation_21.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["pair_id", "e_i", "e_j", "noisy_or", "actual", "fitted", "residual", "loocv_pred", "loocv_residual"])
    for k, r in enumerate(rows):
        w.writerow([r["pair_id"], r["e_i"], r["e_j"], r["noisy_or"], y[k], pred[k], y[k] - pred[k], lo[k], lr[k]])

tset = {r["pair_id"] for r in rows}
pr = []
for i, j in itertools.combinations(ids, 2):
    pid = "%s+%s" % (i, j)
    if pid in tset: continue
    a_, b_ = E[i], E[j]
    pr.append({"pair_id": pid, "category_i": i, "category_j": j,
               "category_i_name": cats[i]["category_name"], "category_j_name": cats[j]["category_name"],
               "e_i": a_, "e_j": b_, "sum_individual_errors": a_ + b_,
               "overlap_correction": a_ * b_ / 100.0, "noisy_or": nor(a_, b_),
               "predicted_pair_error": a + b * nor(a_, b_)})
assert len(pr) == 34
with open(P + "/predictions/noisyor_remaining_34_predictions.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(pr[0].keys())); w.writeheader(); w.writerows(pr)

tmap = {r["pair_id"]: r for r in rows}; pmap = {q["pair_id"]: q for q in pr}
allr = []
for i, j in itertools.combinations(ids, 2):
    pid = "%s+%s" % (i, j)
    if pid in tmap:
        v, s = tmap[pid]["actual_pair_error"], "ACTUAL"
    else:
        v, s = pmap[pid]["predicted_pair_error"], "NOISY_OR_REGRESSION"
    allr.append({"pair_id": pid, "category_i": i, "category_j": j,
                 "e_i": E[i], "e_j": E[j], "noisy_or": nor(E[i], E[j]),
                 "pair_error": v, "source": s})
na = sum(1 for r in allr if r["source"] == "ACTUAL")
assert len(allr) == 55 and na == 21
with open(P + "/predictions/noisyor_all_55_pair_errors.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(allr[0].keys())); w.writeheader(); w.writerows(allr)

M = {i: {i: E[i]} for i in ids}
srcm = {(r["category_i"], r["category_j"]): r["source"] for r in allr}
for r in allr:
    M[r["category_i"]][r["category_j"]] = M[r["category_j"]][r["category_i"]] = r["pair_error"]
for i in ids:
    for j in ids: assert abs(M[i][j] - M[j][i]) < TOL
with open(P + "/predictions/noisyor_11x11_error_matrix.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["category"] + ids)
    for i in ids: w.writerow([i] + ["%.6f" % M[i][j] for j in ids])
with open(P + "/predictions/noisyor_11x11_source_matrix.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["category"] + ids)
    for i in ids:
        w.writerow([i] + ["DIAGONAL_SINGLE_CATEGORY" if i == j else srcm[(i, j) if i < j else (j, i)] for j in ids])

print("EQUATION: predicted = %.6f + %.6f * noisyOR   (noisyOR = e_i + e_j - e_i*e_j/100)" % (a, b))
print("  n=%d  R2 %.6f | MAE %.4f pp | RMSE %.4f pp | LOOCV MAE %.4f | LOOCV RMSE %.4f"
      % (n, r2, mae, rmse, loo_mae, loo_rmse))
print("  vs Section 10 linear: MAE 4.8094 RMSE 5.6432 LOOCV MAE 5.470 RMSE 6.631")
print("  55 = %d ACTUAL + %d NOISY_OR_REGRESSION" % (na, 55 - na))
pv = [q["predicted_pair_error"] for q in pr]
print("  34 estimates range %.4f .. %.4f (outside [0,100]: %d)" % (min(pv), max(pv), sum(1 for v in pv if v < 0 or v > 100)))
print()
hdr = "      " + "".join("%8s" % j for j in ids); print(hdr); print("-" * len(hdr))
for i in ids: print("  %s  " % i + "".join("%8.2f" % M[i][j] for j in ids))
