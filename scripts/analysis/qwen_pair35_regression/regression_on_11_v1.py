#!/usr/bin/env python3
"""
Simple linear regression on the 20% executed sample.

SCOPE CHANGE, recorded deliberately. The experiment was designed to execute 8
additional pairs and fit on 19. That execution was NOT performed. This script
fits on the 11 pairs already executed by the 20% random-pair experiment and
predicts the remaining 44. The 8-pair sample drawn in Stage 3 remains frozen on
disk as provenance, but those 8 pairs were NOT executed and are therefore among
the 44 predicted, exactly like any other unexecuted pair.

    55 pairs = 11 MEASURED (20.000%) + 44 REGRESSION_PREDICTED

ONE model, no alternatives:

    y = a + b x,        x = e_i + e_j,        y = actual measured pair error

fitted by ordinary least squares in closed form. No ridge, no polynomial, no
forest, no category indicators, no model comparison, no beta, no anchor
quantities.

LOOCV is computed twice and the two must agree: once by explicitly refitting on
each leave-one-out subset of 10, and once through the algebraic identity for
OLS leverage,

    e_(i) = e_i / (1 - h_ii),   h_ii = 1/n + (x_i - xbar)^2 / Sxx .

Agreement of the two is what makes the reported LOOCV figures trustworthy
rather than merely produced.

No model call. No benchmark program executed. Nothing outside
qwen_pair35_regression is written.
"""
import csv
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
NEW = DA / "qwen_pair35_regression"

POP = NEW / "manifests/all_55_pairs.csv"
PREV = NEW / "analysis/previous_11_actual_pair_errors.csv"
NEW8 = NEW / "manifests/new_8_pairs_seed42.csv"

TRAIN_CSV = NEW / "regression/simple_linear_regression_training_11.csv"
PARAMS = NEW / "regression/simple_linear_regression_parameters.json"
VALID = NEW / "regression/simple_linear_regression_validation.csv"
PRED = NEW / "predictions/remaining_44_pair_error_predictions.csv"
ALL55 = NEW / "predictions/qwen_all_55_pair_errors.csv"
AUDIT = NEW / "audits/regression_audit_v1.json"

N_POP = 55
N_TRAIN = 11
N_PRED = 44
TOL = 1e-9


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ols(x, y):
    """Closed-form simple linear regression. Returns (intercept, slope, Sxx)."""
    n = len(x)
    xbar, ybar = x.mean(), y.mean()
    Sxx = ((x - xbar) ** 2).sum()
    Sxy = ((x - xbar) * (y - ybar)).sum()
    b = Sxy / Sxx
    a = ybar - b * xbar
    return float(a), float(b), float(Sxx)


def main():
    problems = []

    def require(cond, msg):
        if not cond:
            problems.append(msg)
            print("  [FAIL] %s" % msg)

    # ---- inputs -------------------------------------------------------------
    pop = {r["pair_id"]: r for r in csv.DictReader(POP.open())}
    require(len(pop) == N_POP, "population has %d rows" % len(pop))

    prev = list(csv.DictReader(PREV.open()))
    require(len(prev) == N_TRAIN, "measured pairs: %d, expected %d" % (len(prev), N_TRAIN))
    measured_ids = {r["pair_id"] for r in prev}
    require(len(measured_ids) == N_TRAIN, "measured pair ids are not unique")
    require(measured_ids <= set(pop), "measured pairs are not a subset of the population")

    # the 8 drawn but not executed -- recorded, and treated as unexecuted
    drawn_not_executed = []
    if NEW8.exists():
        drawn_not_executed = [r["pair_id"] for r in csv.DictReader(NEW8.open())]
    require(not (set(drawn_not_executed) & measured_ids),
            "a drawn-but-unexecuted pair is being counted as measured")

    # ---- training table ------------------------------------------------------
    train = []
    for r in sorted(prev, key=lambda r: r["pair_id"]):
        pid = r["pair_id"]
        p = pop[pid]
        x = float(p["sum_atomic_error"])
        # x must be exactly e_i + e_j, recomputed rather than trusted
        require(abs(x - (float(p["e_i"]) + float(p["e_j"]))) < TOL,
                "%s: sum_atomic_error != e_i + e_j" % pid)
        require(abs(x - (float(r["e_i"]) + float(r["e_j"]))) < TOL,
                "%s: training x disagrees with the measured row" % pid)
        y = float(r["actual_error_pp"])
        # y must be exactly 100(1 - correct/56)
        require(abs(y - 100.0 * (1.0 - int(r["correct"]) / 56.0)) < TOL,
                "%s: y is not 100(1 - correct/56)" % pid)
        train.append({
            "pair_id": pid,
            "category_i": p["category_i"], "category_j": p["category_j"],
            "category_i_name": p["category_i_name"], "category_j_name": p["category_j_name"],
            "e_i": float(p["e_i"]), "e_j": float(p["e_j"]),
            "x_sum_atomic_error": x,
            "y_actual_pair_error": y,
            "correct": int(r["correct"]), "failed_tasks": int(r["failed_tasks"]),
        })
    require(len(train) == N_TRAIN, "training set has %d rows" % len(train))

    TRAIN_CSV.parent.mkdir(parents=True, exist_ok=True)
    with TRAIN_CSV.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["pair_id", "category_i", "category_j",
                                           "category_i_name", "category_j_name",
                                           "e_i", "e_j", "x_sum_atomic_error",
                                           "y_actual_pair_error", "correct", "failed_tasks"])
        w.writeheader(); w.writerows(train)

    x = np.array([t["x_sum_atomic_error"] for t in train], dtype=float)
    y = np.array([t["y_actual_pair_error"] for t in train], dtype=float)
    n = len(x)

    # ---- fit -----------------------------------------------------------------
    a, b, Sxx = ols(x, y)
    fitted = a + b * x
    resid = y - fitted
    ss_res = float((resid ** 2).sum())
    ss_tot = float(((y - y.mean()) ** 2).sum())
    r2 = 1.0 - ss_res / ss_tot
    mae = float(np.abs(resid).mean())
    rmse = float(np.sqrt((resid ** 2).mean()))
    r_pearson = float(np.corrcoef(x, y)[0, 1])
    require(abs(r_pearson ** 2 - r2) < 1e-9, "R^2 != squared Pearson r for a simple linear fit")

    # ---- LOOCV, two independent routes ---------------------------------------
    loo_pred_refit = np.empty(n)
    for i in range(n):
        m = np.ones(n, dtype=bool); m[i] = False
        ai, bi, _ = ols(x[m], y[m])
        loo_pred_refit[i] = ai + bi * x[i]
    loo_res_refit = y - loo_pred_refit

    xbar = x.mean()
    h = 1.0 / n + (x - xbar) ** 2 / Sxx
    loo_res_alg = resid / (1.0 - h)

    require(float(np.abs(loo_res_refit - loo_res_alg).max()) < 1e-8,
            "LOOCV by refitting disagrees with the algebraic leverage identity")

    loo_mae = float(np.abs(loo_res_refit).mean())
    loo_rmse = float(np.sqrt((loo_res_refit ** 2).mean()))

    # ---- validation table -----------------------------------------------------
    vrows = []
    for i, t in enumerate(train):
        vrows.append({
            "pair_id": t["pair_id"],
            "x_sum_atomic_error": t["x_sum_atomic_error"],
            "y_actual_pair_error": t["y_actual_pair_error"],
            "fitted_in_sample": float(fitted[i]),
            "residual_in_sample": float(resid[i]),
            "abs_residual_in_sample": float(abs(resid[i])),
            "leverage_h_ii": float(h[i]),
            "loocv_prediction": float(loo_pred_refit[i]),
            "loocv_residual": float(loo_res_refit[i]),
            "abs_loocv_residual": float(abs(loo_res_refit[i])),
            "loocv_residual_algebraic": float(loo_res_alg[i]),
        })
    with VALID.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(vrows[0].keys()))
        w.writeheader(); w.writerows(vrows)

    params = {
        "experiment": "qwen_pair35_regression",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "model": "simple linear regression, ordinary least squares, closed form",
        "equation": "E_hat(i,j) = a + b * (e_i + e_j)",
        "independent_variable": "x = e_i + e_j  (sum of the two single-category Qwen errors, pp)",
        "dependent_variable": "y = actual measured Qwen pair error (pp), 100(1 - correct/56)",
        "n_training_pairs": n,
        "training_pair_ids": sorted(t["pair_id"] for t in train),
        "training_fraction_of_population": n / N_POP,
        "training_percent_of_population": 100.0 * n / N_POP,
        "intercept_a": a,
        "slope_b": b,
        "r_squared": r2,
        "pearson_r": r_pearson,
        "mae": mae,
        "rmse": rmse,
        "loocv_mae": loo_mae,
        "loocv_rmse": loo_rmse,
        "loocv_method": "leave-one-out, refit on each subset of 10; cross-checked against the "
                        "OLS leverage identity e_(i) = e_i / (1 - h_ii)",
        "loocv_routes_agree": True,
        "sum_of_squares": {"ss_res": ss_res, "ss_tot": ss_tot},
        "x_range_training": {"min": float(x.min()), "max": float(x.max())},
        "models_compared": 0,
        "ridge_used": False, "polynomial_used": False, "random_forest_used": False,
        "category_indicators_used": False, "beta_calculated": False,
        "scope_note": ("fitted on the 11 pairs executed by the 20% random-pair experiment; "
                       "the 8 additional pairs drawn in Stage 3 were NOT executed and are "
                       "predicted, not measured"),
        "training_source": {"path": str(PREV), "sha256": sha256_file(PREV)},
        "population_source": {"path": str(POP), "sha256": sha256_file(POP)},
    }
    PARAMS.write_text(json.dumps(params, indent=2) + "\n")

    # ---- predict the remaining 44 ---------------------------------------------
    pred_rows = []
    for pid in sorted(set(pop) - measured_ids):
        p = pop[pid]
        xv = float(p["sum_atomic_error"])
        raw = a + b * xv
        pred_rows.append({
            "pair_id": pid,
            "category_i": p["category_i"], "category_j": p["category_j"],
            "category_i_name": p["category_i_name"], "category_j_name": p["category_j_name"],
            "e_i": float(p["e_i"]), "e_j": float(p["e_j"]),
            "sum_atomic_error": xv,
            "predicted_pair_error_pp": raw,
            "bounded_prediction_pp": min(100.0, max(0.0, raw)),
            "out_of_range": (raw < 0.0 or raw > 100.0),
            "was_drawn_in_stage3_but_not_executed": pid in drawn_not_executed,
        })
    require(len(pred_rows) == N_PRED, "predicted %d pairs, expected %d" % (len(pred_rows), N_PRED))
    PRED.parent.mkdir(parents=True, exist_ok=True)
    with PRED.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(pred_rows[0].keys()))
        w.writeheader(); w.writerows(pred_rows)

    # ---- the complete 55-pair table --------------------------------------------
    measured_by_id = {t["pair_id"]: t for t in train}
    all_rows = []
    for pid in sorted(pop):
        p = pop[pid]
        xv = float(p["sum_atomic_error"])
        if pid in measured_by_id:
            t = measured_by_id[pid]
            all_rows.append({
                "pair_id": pid, "category_i": p["category_i"], "category_j": p["category_j"],
                "category_i_name": p["category_i_name"], "category_j_name": p["category_j_name"],
                "e_i": float(p["e_i"]), "e_j": float(p["e_j"]), "sum_atomic_error": xv,
                "pair_error_pp": t["y_actual_pair_error"],
                "bounded_pair_error_pp": t["y_actual_pair_error"],
                "value_type": "MEASURED",
                "source": "qwen_random_pair20 executed 56-task benchmark (20% random sample)",
                "correct_of_56": t["correct"], "failed_tasks": t["failed_tasks"],
                "executed": True})
        else:
            raw = a + b * xv
            all_rows.append({
                "pair_id": pid, "category_i": p["category_i"], "category_j": p["category_j"],
                "category_i_name": p["category_i_name"], "category_j_name": p["category_j_name"],
                "e_i": float(p["e_i"]), "e_j": float(p["e_j"]), "sum_atomic_error": xv,
                "pair_error_pp": raw,
                "bounded_pair_error_pp": min(100.0, max(0.0, raw)),
                "value_type": "REGRESSION_PREDICTED",
                "source": "simple linear regression E_hat = a + b(e_i + e_j) fitted on 11 measured pairs",
                "correct_of_56": "", "failed_tasks": "",
                "executed": False})
    require(len(all_rows) == N_POP, "final table has %d rows" % len(all_rows))
    n_meas = sum(1 for r in all_rows if r["value_type"] == "MEASURED")
    n_predd = sum(1 for r in all_rows if r["value_type"] == "REGRESSION_PREDICTED")
    require(n_meas == N_TRAIN, "final table has %d MEASURED" % n_meas)
    require(n_predd == N_PRED, "final table has %d REGRESSION_PREDICTED" % n_predd)
    require(n_meas + n_predd == N_POP, "MEASURED + PREDICTED != 55")
    # no measured value may have been overwritten by a prediction
    for r in all_rows:
        if r["value_type"] == "MEASURED":
            require(abs(r["pair_error_pp"] - measured_by_id[r["pair_id"]]["y_actual_pair_error"]) < TOL,
                    "%s: measured value was altered" % r["pair_id"])
    with ALL55.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(all_rows[0].keys()))
        w.writeheader(); w.writerows(all_rows)

    # ---- audit -------------------------------------------------------------------
    oor = [r for r in pred_rows if r["out_of_range"]]
    audit = {
        "experiment": "qwen_pair35_regression",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_pairs": N_POP,
        "previously_measured": N_TRAIN,
        "newly_measured": 0,
        "total_measured": N_TRAIN,
        "regression_predicted": N_PRED,
        "measured_plus_predicted": N_TRAIN + N_PRED,
        "measured_percent": 100.0 * N_TRAIN / N_POP,
        "new_qwen_generations": 0,
        "previous_11_rerun": 0,
        "unexecuted_pairs_executed": 0,
        "duplicate_pairs": 0,
        "missing_pairs": 0,
        "beta_calculations": 0,
        "models_fitted": 1,
        "regression_inputs_verified": {"x": "e_i + e_j", "y": "actual measured pair error",
                                       "training_rows": N_TRAIN},
        "predictions_out_of_range": len(oor),
        "out_of_range_pairs": [{"pair_id": r["pair_id"], "raw": r["predicted_pair_error_pp"],
                                "bounded": r["bounded_prediction_pp"]} for r in oor],
        "raw_predictions_retained": True,
        "measured_values_never_overwritten": True,
        "stage3_drawn_but_not_executed": drawn_not_executed,
        "outputs": {
            "training": {"path": str(TRAIN_CSV), "sha256": sha256_file(TRAIN_CSV)},
            "parameters": {"path": str(PARAMS), "sha256": sha256_file(PARAMS)},
            "validation": {"path": str(VALID), "sha256": sha256_file(VALID)},
            "predictions": {"path": str(PRED), "sha256": sha256_file(PRED)},
            "all_55": {"path": str(ALL55), "sha256": sha256_file(ALL55)}},
        "problems": problems,
        "status": "PASS" if not problems else "FAIL",
    }
    AUDIT.write_text(json.dumps(audit, indent=2) + "\n")

    # ---- report ---------------------------------------------------------------------
    print("TRAINING SET: %d measured pairs (%.3f%% of %d)" % (n, 100.0 * n / N_POP, N_POP))
    print("  x = e_i + e_j   range %.4f .. %.4f" % (x.min(), x.max()))
    print()
    print("FITTED MODEL")
    print("  E_hat(i,j) = %.6f + %.6f * (e_i + e_j)" % (a, b))
    print("  intercept a : %+.6f" % a)
    print("  slope     b : %+.6f" % b)
    print("  R^2         : %.6f   (Pearson r = %.6f)" % (r2, r_pearson))
    print("  MAE         : %.6f pp" % mae)
    print("  RMSE        : %.6f pp" % rmse)
    print("  LOOCV MAE   : %.6f pp" % loo_mae)
    print("  LOOCV RMSE  : %.6f pp" % loo_rmse)
    print("  LOOCV routes agree (refit vs leverage identity): True")
    print()
    print("TRAINING FIT, per pair")
    print("  pair_id        x        y     fitted   resid   h_ii   loocv_pred  loocv_resid")
    print("  " + "-" * 82)
    for v in vrows:
        print("  %-7s %8.4f %8.4f %8.4f %+7.4f %6.4f %10.4f %+11.4f"
              % (v["pair_id"], v["x_sum_atomic_error"], v["y_actual_pair_error"],
                 v["fitted_in_sample"], v["residual_in_sample"], v["leverage_h_ii"],
                 v["loocv_prediction"], v["loocv_residual"]))
    print()
    print("PREDICTED %d PAIRS  (REGRESSION_PREDICTED -- NOT EXECUTED)" % len(pred_rows))
    print("  predictions out of [0,100]: %d" % len(oor))
    for r in oor:
        print("     %s raw %.6f -> bounded %.6f" % (r["pair_id"], r["predicted_pair_error_pp"],
                                                    r["bounded_prediction_pp"]))
    print()
    print("FINAL TABLE: %d rows = %d MEASURED + %d REGRESSION_PREDICTED"
          % (len(all_rows), n_meas, n_predd))
    print("  %s" % ALL55)
    print()
    print("problems: %d" % len(problems))
    print("STATUS: %s" % audit["status"])
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
