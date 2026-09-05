#!/usr/bin/env python3
"""
STAGE 4 -- regression plot, and prediction of the unmeasured pairs.

Uses the single fitted line from Stage 3. No refitting, no second model, no
beta, no LOOCV. No Qwen is executed: every value produced here is model output.
"""
import csv, itertools, json, os
from datetime import datetime, timezone

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NEW = "/ourdisk/hpc/synergy/research6302/dont_archive/qwen_pair35_regression"
RES = json.load(open(NEW + "/regression/simple_linear_regression_results.json"))
a, b = RES["intercept"], RES["slope"]

train = list(csv.DictReader(open(NEW + "/regression/simple_linear_regression_training_15.csv")))
cats = {r["category_id"]: r for r in csv.DictReader(open(NEW + "/manifests/single_category_errors.csv"))}
assert len(cats) == 11 and len(train) == 15

# ---------------------------------------------------------------- the plot --
x = np.array([float(r["sum_individual_errors"]) for r in train])
y = np.array([float(r["actual_pair_error"]) for r in train])
xs = np.linspace(0, 95, 200)

fig, ax = plt.subplots(figsize=(7.2, 5.4), dpi=160)
ax.plot(xs, a + b * xs, "-", color="#1f4e79", lw=2,
        label="fit:  $\\hat{e}_{ij} = %.4f %+.4f\\,(e_i+e_j)$" % (a, b))
ax.scatter(x, y, s=52, color="#c0392b", zorder=3, edgecolor="white", linewidth=0.8,
           label="actual measured pairs (15)")
for xi, yi in zip(x, y):
    ax.plot([xi, xi], [yi, a + b * xi], color="#999999", lw=0.8, zorder=2)
ax.set_xlabel("$e_i + e_j$  (sum of individual category errors, pp)")
ax.set_ylabel("actual two-category error (pp)")
ax.set_title("Qwen two-category pair error vs. sum of individual errors\n"
             "$R^2 = %.4f$,  MAE $= %.3f$ pp,  RMSE $= %.3f$ pp"
             % (RES["r_squared"], RES["mae"], RES["rmse"]), fontsize=11)
ax.set_xlim(0, 95); ax.set_ylim(0, 95)
ax.grid(alpha=0.25, linewidth=0.6)
ax.legend(loc="upper left", fontsize=9, framealpha=0.95)
fig.tight_layout()
plot_path = NEW + "/regression/simple_linear_regression_plot.png"
fig.savefig(plot_path)
plt.close(fig)

# --------------------------------------------------------- the predictions --
measured = {r["pair_id"]: r for r in train}
all_pairs = ["%s+%s" % (i, j) for i, j in itertools.combinations(sorted(cats), 2)]
assert len(all_pairs) == 55

pred_rows = []
for pid in all_pairs:
    if pid in measured:
        continue
    ci, cj = pid.split("+")
    e_i, e_j = float(cats[ci]["e_i"]), float(cats[cj]["e_i"])
    s = e_i + e_j
    pred_rows.append({
        "pair_id": pid, "category_i": ci, "category_j": cj,
        "category_i_name": cats[ci]["category_name"],
        "category_j_name": cats[cj]["category_name"],
        "e_i": e_i, "e_j": e_j,
        "sum_individual_errors": s,
        "predicted_pair_error": a + b * s,
    })
n_pred = len(pred_rows)
assert n_pred == 55 - len(train), n_pred

out = NEW + "/predictions/remaining_%d_pair_predictions.csv" % n_pred
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(pred_rows[0].keys()))
    w.writeheader(); w.writerows(pred_rows)

json.dump({"stage": "STAGE 4", "generated_at": datetime.now(timezone.utc).isoformat(),
           "measured_pairs": len(train), "predicted_pairs": n_pred,
           "total": len(train) + n_pred, "equation": RES["equation"],
           "qwen_executed": 0, "beta_calculated": False,
           "plot": plot_path, "predictions": out},
          open(NEW + "/predictions/stage4_metadata.json", "w"), indent=2)

vals = [r["predicted_pair_error"] for r in pred_rows]
print("plot        : %s" % plot_path)
print("predictions : %s" % out)
print("measured %d + predicted %d = %d" % (len(train), n_pred, len(train) + n_pred))
print("predicted range %.4f .. %.4f pp   (outside [0,100]: %d)"
      % (min(vals), max(vals), sum(1 for v in vals if v < 0 or v > 100)))
print()
print("pair     categories                                        e_i       e_j    e_i+e_j   predicted")
print("-" * 100)
for r in sorted(pred_rows, key=lambda r: r["predicted_pair_error"]):
    print("%-7s  %-44s %8.4f %9.4f %10.4f %11.4f"
          % (r["pair_id"], r["category_i_name"] + "+" + r["category_j_name"],
             r["e_i"], r["e_j"], r["sum_individual_errors"], r["predicted_pair_error"]))
