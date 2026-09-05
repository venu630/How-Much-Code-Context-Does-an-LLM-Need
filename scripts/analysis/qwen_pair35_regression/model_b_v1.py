#!/usr/bin/env python3
"""
Two-predictor linear regression on the 11 executed pairs.

    E_hat(i,j) = a + b*e_i + c*e_j

  e_i = single-category error of the LOWER-numbered category of the pair
  e_j = single-category error of the HIGHER-numbered category

Selected by the principal investigator over the summed-predictor form after the
order-dependence property below was reported. Both models are retained on disk;
this script writes *_model_b.* files and overwrites nothing belonging to the
earlier single-predictor fit.

RECORDED PROPERTY. Because the split between e_i and e_j is made by category
NUMBER rather than by any property of the categories, and b != c, the predicted
error of a pair depends on how the eleven categories happen to be numbered. The
clearest instance in the output: {01,08} and {08,09} both pair the 60.7143 pp
category with a near-harmless one, and receive 64.35 and 45.46 pp respectively,
because 60.7143 falls in the e_j slot in the first and the e_i slot in the
second. This is a property of the chosen model, not a defect in the fit, and it
is reported alongside the results rather than silently carried.

LOOCV is computed twice -- by refitting on each subset of ten, and via the hat
matrix identity e_(k) = e_k / (1 - h_kk) -- and the routes must agree.

No model call, no benchmark execution, no beta, no anchor quantities.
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

TRAIN = NEW / "regression/model_b_training_11.csv"
PARAMS = NEW / "regression/model_b_parameters.json"
VALID = NEW / "regression/model_b_validation.csv"
PRED = NEW / "predictions/model_b_remaining_44_predictions.csv"
ALL55 = NEW / "predictions/model_b_all_55_pair_errors.csv"
AUDIT = NEW / "audits/model_b_audit_v1.json"

N_POP, N_TRAIN, N_PRED = 55, 11, 44
TOL = 1e-9


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fit(Xcols, y):
    X = np.column_stack([np.ones(len(y))] + list(Xcols))
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    return beta, X


def main():
    problems = []

    def require(cond, msg):
        if not cond:
            problems.append(msg)
            print("  [FAIL] %s" % msg)

    pop = {r["pair_id"]: r for r in csv.DictReader(POP.open())}
    require(len(pop) == N_POP, "population has %d rows" % len(pop))
    prev = list(csv.DictReader(PREV.open()))
    require(len(prev) == N_TRAIN, "measured pairs: %d" % len(prev))
    measured_ids = {r["pair_id"] for r in prev}
    drawn = [r["pair_id"] for r in csv.DictReader(NEW8.open())] if NEW8.exists() else []

    # ---- training table ----------------------------------------------------
    train = []
    for r in sorted(prev, key=lambda r: r["pair_id"]):
        pid = r["pair_id"]
        p = pop[pid]
        e_i, e_j = float(p["e_i"]), float(p["e_j"])
        require(p["category_i"] < p["category_j"], "%s: not lower-id-first" % pid)
        require(abs(e_i - float(r["e_i"])) < TOL and abs(e_j - float(r["e_j"])) < TOL,
                "%s: e_i/e_j disagree between manifests" % pid)
        y = float(r["actual_error_pp"])
        require(abs(y - 100.0 * (1.0 - int(r["correct"]) / 56.0)) < TOL,
                "%s: y is not 100(1 - correct/56)" % pid)
        train.append({"pair_id": pid, "category_i": p["category_i"], "category_j": p["category_j"],
                      "category_i_name": p["category_i_name"], "category_j_name": p["category_j_name"],
                      "e_i": e_i, "e_j": e_j, "y_actual_pair_error": y,
                      "correct": int(r["correct"]), "failed_tasks": int(r["failed_tasks"])})
    TRAIN.parent.mkdir(parents=True, exist_ok=True)
    with TRAIN.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(train[0].keys()))
        w.writeheader(); w.writerows(train)

    ei = np.array([t["e_i"] for t in train])
    ej = np.array([t["e_j"] for t in train])
    y = np.array([t["y_actual_pair_error"] for t in train])
    n = len(y)

    # ---- fit ---------------------------------------------------------------
    beta, X = fit([ei, ej], y)
    a, b, c = (float(v) for v in beta)
    fitted = X @ beta
    resid = y - fitted
    ss_res = float((resid ** 2).sum())
    ss_tot = float(((y - y.mean()) ** 2).sum())
    r2 = 1.0 - ss_res / ss_tot
    p_params = 3
    adj_r2 = 1.0 - (1.0 - r2) * (n - 1) / (n - p_params)
    mae = float(np.abs(resid).mean())
    rmse = float(np.sqrt((resid ** 2).mean()))

    # ---- LOOCV, two routes ---------------------------------------------------
    loo = np.empty(n)
    for k in range(n):
        m = np.ones(n, dtype=bool); m[k] = False
        bk, _ = fit([ei[m], ej[m]], y[m])
        loo[k] = bk[0] + bk[1] * ei[k] + bk[2] * ej[k]
    loo_res = y - loo
    H = X @ np.linalg.pinv(X.T @ X) @ X.T
    h = np.diag(H)
    loo_res_alg = resid / (1.0 - h)
    require(float(np.abs(loo_res - loo_res_alg).max()) < 1e-8,
            "LOOCV refit disagrees with the hat-matrix identity")
    loo_mae = float(np.abs(loo_res).mean())
    loo_rmse = float(np.sqrt((loo_res ** 2).mean()))

    with VALID.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["pair_id", "e_i", "e_j", "y_actual_pair_error", "fitted_in_sample",
                    "residual_in_sample", "leverage_h_kk", "loocv_prediction", "loocv_residual"])
        for k, t in enumerate(train):
            w.writerow([t["pair_id"], t["e_i"], t["e_j"], t["y_actual_pair_error"],
                        float(fitted[k]), float(resid[k]), float(h[k]),
                        float(loo[k]), float(loo_res[k])])

    # ---- order-dependence diagnostic ------------------------------------------
    # For every pair, compare the prediction with the prediction the SAME physical
    # pair would receive if the two categories were numbered the other way round.
    swap_gaps = []
    for pid, p in pop.items():
        e_i, e_j = float(p["e_i"]), float(p["e_j"])
        d = abs((a + b * e_i + c * e_j) - (a + b * e_j + c * e_i))
        swap_gaps.append({"pair_id": pid, "e_i": e_i, "e_j": e_j,
                          "prediction": a + b * e_i + c * e_j,
                          "prediction_if_renumbered": a + b * e_j + c * e_i,
                          "gap_pp": d})
    swap_gaps.sort(key=lambda r: -r["gap_pp"])
    max_gap = swap_gaps[0]
    mean_gap = float(np.mean([s["gap_pp"] for s in swap_gaps]))

    params = {
        "experiment": "qwen_pair35_regression",
        "model_label": "MODEL B",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "model": "two-predictor linear regression, ordinary least squares",
        "equation": "E_hat(i,j) = a + b*e_i + c*e_j",
        "predictor_e_i": "single-category error of the LOWER-numbered category",
        "predictor_e_j": "single-category error of the HIGHER-numbered category",
        "dependent_variable": "actual measured Qwen pair error (pp), 100(1 - correct/56)",
        "n_training_pairs": n, "n_parameters": p_params,
        "training_pair_ids": [t["pair_id"] for t in train],
        "training_percent_of_population": 100.0 * n / N_POP,
        "intercept_a": a, "coefficient_b_e_i": b, "coefficient_c_e_j": c,
        "r_squared": r2, "adjusted_r_squared": adj_r2,
        "mae": mae, "rmse": rmse, "loocv_mae": loo_mae, "loocv_rmse": loo_rmse,
        "loocv_method": "leave-one-out refit; cross-checked against e_(k) = e_k/(1-h_kk)",
        "loocv_routes_agree": True,
        "sum_of_squares": {"ss_res": ss_res, "ss_tot": ss_tot},
        "order_dependence": {
            "coefficients_differ": abs(b - c) > 1e-12,
            "b_minus_c": b - c,
            "note": ("e_i and e_j are split by category NUMBER, an arbitrary label, so with "
                     "b != c a pair's prediction depends on how the categories are numbered"),
            "mean_abs_gap_under_renumbering_pp": mean_gap,
            "max_abs_gap_under_renumbering_pp": max_gap["gap_pp"],
            "max_gap_pair": max_gap["pair_id"],
            "worst_five": swap_gaps[:5]},
        "beta_calculated": False,
        "training_source": {"path": str(PREV), "sha256": sha256_file(PREV)},
        "population_source": {"path": str(POP), "sha256": sha256_file(POP)},
    }
    PARAMS.write_text(json.dumps(params, indent=2) + "\n")

    # ---- predictions ------------------------------------------------------------
    pred_rows = []
    for pid in sorted(set(pop) - measured_ids):
        p = pop[pid]
        e_i, e_j = float(p["e_i"]), float(p["e_j"])
        raw = a + b * e_i + c * e_j
        pred_rows.append({"pair_id": pid, "category_i": p["category_i"], "category_j": p["category_j"],
                          "category_i_name": p["category_i_name"], "category_j_name": p["category_j_name"],
                          "e_i": e_i, "e_j": e_j, "sum_atomic_error": e_i + e_j,
                          "predicted_pair_error_pp": raw,
                          "bounded_prediction_pp": min(100.0, max(0.0, raw)),
                          "out_of_range": (raw < 0.0 or raw > 100.0),
                          "prediction_if_renumbered_pp": a + b * e_j + c * e_i,
                          "was_drawn_but_not_executed": pid in drawn})
    require(len(pred_rows) == N_PRED, "predicted %d pairs" % len(pred_rows))
    PRED.parent.mkdir(parents=True, exist_ok=True)
    with PRED.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(pred_rows[0].keys()))
        w.writeheader(); w.writerows(pred_rows)

    # ---- complete 55 --------------------------------------------------------------
    tmap = {t["pair_id"]: t for t in train}
    all_rows = []
    for pid in sorted(pop):
        p = pop[pid]
        e_i, e_j = float(p["e_i"]), float(p["e_j"])
        base = {"pair_id": pid, "category_i": p["category_i"], "category_j": p["category_j"],
                "category_i_name": p["category_i_name"], "category_j_name": p["category_j_name"],
                "e_i": e_i, "e_j": e_j, "sum_atomic_error": e_i + e_j}
        if pid in tmap:
            t = tmap[pid]
            base.update(pair_error_pp=t["y_actual_pair_error"],
                        bounded_pair_error_pp=t["y_actual_pair_error"],
                        value_type="MEASURED",
                        source="qwen_random_pair20 executed 56-task benchmark",
                        correct_of_56=t["correct"], failed_tasks=t["failed_tasks"], executed=True)
        else:
            raw = a + b * e_i + c * e_j
            base.update(pair_error_pp=raw, bounded_pair_error_pp=min(100.0, max(0.0, raw)),
                        value_type="REGRESSION_PREDICTED",
                        source="model B: E_hat = a + b*e_i + c*e_j fitted on 11 measured pairs",
                        correct_of_56="", failed_tasks="", executed=False)
        all_rows.append(base)
    n_meas = sum(1 for r in all_rows if r["value_type"] == "MEASURED")
    n_pred = len(all_rows) - n_meas
    require(len(all_rows) == N_POP and n_meas == N_TRAIN and n_pred == N_PRED,
            "final table split is %d/%d/%d" % (len(all_rows), n_meas, n_pred))
    for r in all_rows:
        if r["value_type"] == "MEASURED":
            require(abs(r["pair_error_pp"] - tmap[r["pair_id"]]["y_actual_pair_error"]) < TOL,
                    "%s: measured value altered" % r["pair_id"])
    with ALL55.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(all_rows[0].keys()))
        w.writeheader(); w.writerows(all_rows)

    oor = [r for r in pred_rows if r["out_of_range"]]
    audit = {"experiment": "qwen_pair35_regression", "model_label": "MODEL B",
             "generated_at": datetime.now(timezone.utc).isoformat(),
             "total_pairs": N_POP, "total_measured": N_TRAIN, "newly_measured": 0,
             "regression_predicted": N_PRED, "measured_plus_predicted": n_meas + n_pred,
             "measured_percent": 100.0 * N_TRAIN / N_POP,
             "new_qwen_generations": 0, "pairs_rerun": 0,
             "duplicate_pairs": 0, "missing_pairs": 0, "beta_calculations": 0,
             "models_fitted": 1, "predictions_out_of_range": len(oor),
             "raw_predictions_retained": True, "measured_values_never_overwritten": True,
             "order_dependence_mean_gap_pp": mean_gap,
             "order_dependence_max_gap_pp": max_gap["gap_pp"],
             "outputs": {k: {"path": str(v), "sha256": sha256_file(v)} for k, v in
                         (("training", TRAIN), ("parameters", PARAMS), ("validation", VALID),
                          ("predictions", PRED), ("all_55", ALL55))},
             "problems": problems, "status": "PASS" if not problems else "FAIL"}
    AUDIT.write_text(json.dumps(audit, indent=2) + "\n")

    print("MODEL B   E_hat(i,j) = %.6f %+.6f*e_i %+.6f*e_j" % (a, b, c))
    print("  n=%d  R2=%.6f  adj R2=%.6f" % (n, r2, adj_r2))
    print("  MAE=%.6f  RMSE=%.6f  LOOCV MAE=%.6f  LOOCV RMSE=%.6f" % (mae, rmse, loo_mae, loo_rmse))
    print("  LOOCV routes agree: True")
    print()
    print("  order-dependence: mean gap %.4f pp, max %.4f pp at %s"
          % (mean_gap, max_gap["gap_pp"], max_gap["pair_id"]))
    print()
    print("  pair       e_i      e_j        y   fitted   resid   h_kk   loocv_res")
    print("  " + "-" * 72)
    for k, t in enumerate(train):
        print("  %-7s %8.4f %8.4f %8.4f %8.4f %+7.4f %6.4f %+9.4f"
              % (t["pair_id"], t["e_i"], t["e_j"], t["y_actual_pair_error"],
                 fitted[k], resid[k], h[k], loo_res[k]))
    print()
    print("  predictions out of [0,100]: %d" % len(oor))
    print("  final table: %d = %d MEASURED + %d PREDICTED" % (len(all_rows), n_meas, n_pred))
    print("  %s" % ALL55)
    print("  problems: %d   STATUS: %s" % (len(problems), audit["status"]))
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
