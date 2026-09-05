#!/usr/bin/env python3
"""
STAGE 3 -- fit ONE simple linear regression.

    e_hat(i,j) = a + b * (e_i + e_j)

Fitted with sklearn.linear_model.LinearRegression on the 15 actual measured
pairs. Exactly one model is fitted. No ridge, no polynomial, no forest, no
multiple regression, no feature engineering, no LOOCV, no beta.

The closed-form OLS solution is computed independently and required to agree
with scikit-learn, so the reported coefficients are not taken on trust from one
library call.
"""
import csv, json
from datetime import datetime, timezone

import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

NEW = "/ourdisk/hpc/synergy/research6302/dont_archive/qwen_pair35_regression"
TRAIN = NEW + "/regression/simple_linear_regression_training_15.csv"
OUT = NEW + "/regression/simple_linear_regression_results.json"

rows = list(csv.DictReader(open(TRAIN)))
assert len(rows) == 15, len(rows)

X = np.array([[float(r["sum_individual_errors"])] for r in rows])
y = np.array([float(r["actual_pair_error"]) for r in rows])

model = LinearRegression()
model.fit(X, y)
a = float(model.intercept_)
b = float(model.coef_[0])

pred = model.predict(X)
r2 = float(r2_score(y, pred))
mae = float(mean_absolute_error(y, pred))
rmse = float(np.sqrt(mean_squared_error(y, pred)))

# independent closed-form cross-check
x = X.ravel()
bb = float(((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean()) ** 2).sum())
aa = float(y.mean() - bb * x.mean())
assert abs(aa - a) < 1e-9 and abs(bb - b) < 1e-9, (aa, a, bb, b)

res = {
    "model": "simple linear regression (ordinary least squares)",
    "library": "sklearn.linear_model.LinearRegression",
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "equation": "predicted_pair_error = %.6f + %.6f * (e_i + e_j)" % (a, b),
    "independent_variable": "x = e_i + e_j",
    "dependent_variable": "y = actual measured pair error (pp)",
    "n_training_pairs": len(rows),
    "training_pair_ids": [r["pair_id"] for r in rows],
    "training_percent_of_population": 100.0 * len(rows) / 55,
    "intercept": a,
    "slope": b,
    "r_squared": r2,
    "mae": mae,
    "rmse": rmse,
    "closed_form_crosscheck_agrees": True,
    "models_fitted": 1,
    "beta_calculated": False,
    "loocv_performed": False,
    "training_source": TRAIN,
}
json.dump(res, open(OUT, "w"), indent=2)

print("EQUATION")
print("  Predicted pair error = %.6f + %.6f x (e_i + e_j)" % (a, b))
print()
print("  Intercept : %.6f" % a)
print("  Slope     : %.6f" % b)
print("  R2        : %.6f" % r2)
print("  MAE       : %.6f pp" % mae)
print("  RMSE      : %.6f pp" % rmse)
print("  n         : %d  (%.3f%% of 55)" % (len(rows), 100.0 * len(rows) / 55))
print("  sklearn vs closed-form OLS: identical")
print()
print("  pair          x         y     fitted    residual")
print("  " + "-" * 48)
for r, p_, yy in zip(rows, pred, y):
    print("  %-7s %8.4f %9.4f %9.4f  %+9.4f" % (r["pair_id"], float(r["sum_individual_errors"]), yy, p_, yy - p_))
print()
print("wrote %s" % OUT)
