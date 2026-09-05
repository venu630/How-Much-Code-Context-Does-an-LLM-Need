#!/usr/bin/env python3
"""
STAGES 7 and 8 -- fit candidate beta models and compare them out of sample.

CALIBRATION OBSERVATIONS ONLY. The reserved validation subsets are never read
here; the script asserts that none of them appears in the input.

Bounded prediction, applied consistently everywhere (fitting, CV, and later
enumeration and optimization):

    E_hat_beta(S) = min(100, m_S + beta * d_S)

Candidate models

  A  global beta               1 parameter
        beta_hat = max(0, sum_S d_S (E_act - m_S) / sum_S d_S^2)
     the closed form of the constrained least squares fit, as in section 7 of
     the theory note. The median and mean of the implied beta_S are reported as
     robustness diagnostics, not as the fitted value.

  B  coarse cardinality groups  one beta per group, groups with too few
        observations are merged rather than fitted on air

  C  smooth cardinality         beta(r) = a + b (r - 2), constrained to
        beta(r) >= 0 for r = 2..11

  D  regularised size-specific  beta_2..beta_11 with a second-difference
        penalty; DIAGNOSTIC ONLY and fitted only when the observation count per
        size supports it. lambda is chosen by calibration-only cross validation.

Model selection principle (section 8): choose the simplest model whose held-out
performance is not materially worse than a more complex alternative, where
"materially" is measured against the 1.785714 pp resolution of a 56-task
subset. A complexity increase that buys less than one failed task of held-out
accuracy is not bought.

No model is called. No benchmark program or test is executed.
"""
import argparse, csv, itertools, json, math, sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
NEW = DA / "qwen_combination_error_calibration"
N_TASKS = 56
RESOLUTION = 100.0 / N_TASKS
CAP = 100.0


def predict(m, d, beta):
    return np.minimum(CAP, m + beta * d)


# ---------------------------------------------------------------- model A
def fit_global(m, d, y):
    num = float(np.sum(d * (y - m)))
    den = float(np.sum(d * d))
    return max(0.0, num / den) if den > 0 else 0.0


def pred_global(m, d, params):
    return predict(m, d, params["beta"])


# ---------------------------------------------------------------- model B
def group_of(r, groups):
    for gi, g in enumerate(groups):
        if r in g:
            return gi
    raise ValueError("cardinality %d not covered by %s" % (r, groups))


def fit_coarse(m, d, y, r, groups):
    betas = []
    for g in groups:
        sel = np.isin(r, list(g))
        if not sel.any():
            betas.append(0.0); continue
        num = float(np.sum(d[sel] * (y[sel] - m[sel])))
        den = float(np.sum(d[sel] * d[sel]))
        betas.append(max(0.0, num / den) if den > 0 else 0.0)
    return {"groups": [list(g) for g in groups], "betas": betas}


def pred_coarse(m, d, params, r):
    groups = [set(g) for g in params["groups"]]
    b = np.array([params["betas"][group_of(int(x), groups)] for x in r])
    return predict(m, d, b)


# ---------------------------------------------------------------- model C
def fit_smooth(m, d, y, r):
    """beta(r) = a + b (r-2), least squares on y - m = beta(r) d, then
    projected onto beta(r) >= 0 for r = 2..11 by a small grid refinement."""
    x = (r - 2).astype(float)
    A = np.column_stack([d, d * x])
    z = y - m
    sol, *_ = np.linalg.lstsq(A, z, rcond=None)
    a, b = float(sol[0]), float(sol[1])
    grid = np.arange(2, 12)
    if np.all(a + b * (grid - 2) >= -1e-12):
        return {"a": a, "b": b}
    best, bestsse = None, None
    for aa in np.linspace(0.0, max(0.0, a) + 1.0, 201):
        for bb in np.linspace(-0.2, 0.2, 401):
            if np.any(aa + bb * (grid - 2) < -1e-12):
                continue
            beta = aa + bb * x
            sse = float(np.sum((z - beta * d) ** 2))
            if bestsse is None or sse < bestsse:
                best, bestsse = (aa, bb), sse
    return {"a": float(best[0]), "b": float(best[1])}


def pred_smooth(m, d, params, r):
    beta = params["a"] + params["b"] * (r - 2)
    beta = np.maximum(0.0, beta)
    return predict(m, d, beta)


# ---------------------------------------------------------------- model D
def fit_reg(m, d, y, r, lam, sizes):
    """beta_s per size with second-difference penalty; non-negativity by clipping
    in an iterative projected solve."""
    idx = {s: i for i, s in enumerate(sizes)}
    k = len(sizes)
    A = np.zeros((len(y), k))
    for j, (dj, rj) in enumerate(zip(d, r)):
        A[j, idx[int(rj)]] = dj
    z = y - m
    P = np.zeros((max(0, k - 2), k))
    for i in range(k - 2):
        P[i, i] = 1.0; P[i, i + 1] = -2.0; P[i, i + 2] = 1.0
    M = A.T @ A + lam * (P.T @ P if k > 2 else np.zeros((k, k)))
    v = A.T @ z
    beta = np.linalg.solve(M + 1e-9 * np.eye(k), v)
    for _ in range(200):
        beta = np.maximum(0.0, beta)
        g = M @ beta - v
        beta = beta - 0.5 * g / (np.diag(M) + 1e-9)
    beta = np.maximum(0.0, beta)
    return {"sizes": [int(s) for s in sizes], "betas": [float(x) for x in beta], "lambda": lam}


def pred_reg(m, d, params, r):
    idx = {s: i for i, s in enumerate(params["sizes"])}
    nearest = lambda s: min(params["sizes"], key=lambda t: (abs(t - s), t))
    b = np.array([params["betas"][idx.get(int(x), idx[nearest(int(x))])] for x in r])
    return predict(m, d, b)


# ---------------------------------------------------------------- CV
def loo_cv(fitter, predictor, m, d, y, r):
    n = len(y)
    preds = np.zeros(n)
    for i in range(n):
        keep = np.ones(n, bool); keep[i] = False
        p = fitter(m[keep], d[keep], y[keep], r[keep])
        preds[i] = predictor(m[i:i + 1], d[i:i + 1], p, r[i:i + 1])[0]
    return preds


def metrics(y, p):
    e = p - y
    return dict(
        MAE=float(np.mean(np.abs(e))), RMSE=float(math.sqrt(np.mean(e ** 2))),
        max_abs=float(np.max(np.abs(e))), mean_signed=float(np.mean(e)),
        MAE_tasks=float(np.mean(np.abs(e)) / RESOLUTION),
        under_rate=float(np.mean(e < -1e-9)), over_rate=float(np.mean(e > 1e-9)),
        within_1_task=float(np.mean(np.abs(e) <= RESOLUTION + 1e-9)),
        within_2_tasks=float(np.mean(np.abs(e) <= 2 * RESOLUTION + 1e-9)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", default=None)
    ap.add_argument("--out-prefix", default="qwen_beta")
    args = ap.parse_args()

    res_path = Path(args.results) if args.results else \
        NEW / "calibration/qwen_calibration_combination_results_v1.csv"
    rows = list(csv.DictReader(res_path.open()))

    held = {r["subset_id"] for r in csv.DictReader(
        (NEW / "validation/proposals/qwen_final_validation_subsets.csv").open())}
    leaked = sorted({r["subset_id"] for r in rows} & held)
    if leaked:
        raise RuntimeError("RESERVED VALIDATION SUBSETS PRESENT IN CALIBRATION INPUT: %s" % leaked)

    rows = [r for r in rows if r["beta_defined"].strip().lower() in ("true", "1")]
    m = np.array([float(r["m_S"]) for r in rows])
    d = np.array([float(r["d_S"]) for r in rows])
    y = np.array([float(r["E_actual_pp"]) for r in rows])
    r = np.array([int(r["size"]) for r in rows])
    beta_obs = np.array([float(x["beta_S"]) for x in rows])
    ids = [x["subset_id"] for x in rows]
    n = len(rows)
    print("calibration observations with d_S > 0: %d" % n)
    print("reserved validation subsets excluded  : %d (%s)" % (len(held), ", ".join(sorted(held))))
    print()

    sizes_present = sorted(set(int(x) for x in r))
    counts = {s: int(np.sum(r == s)) for s in sizes_present}
    print("observations by cardinality:", counts)
    print()
    print("implied beta_S by cardinality:")
    for s in sizes_present:
        v = beta_obs[r == s]
        print("   |S|=%-2d n=%-2d  min %.4f  median %.4f  max %.4f"
              % (s, len(v), v.min(), float(np.median(v)), v.max()))
    print()

    candidates = {}

    candidates["A_global"] = dict(
        n_params=1,
        fit=lambda mm, dd, yy, rr: {"beta": fit_global(mm, dd, yy)},
        pred=lambda mm, dd, pp, rr: pred_global(mm, dd, pp))

    GROUPS = [(2,), (3,), (4, 5), (6, 7, 8), (9, 10, 11)]
    usable = [g for g in GROUPS if sum(counts.get(s, 0) for s in g) >= 2]
    merged = []
    for g in GROUPS:
        if sum(counts.get(s, 0) for s in g) >= 2:
            merged.append(g)
        elif merged:
            merged[-1] = tuple(sorted(set(merged[-1]) | set(g)))
        else:
            merged.append(g)
    candidates["B_coarse"] = dict(
        n_params=len(merged),
        fit=lambda mm, dd, yy, rr: fit_coarse(mm, dd, yy, rr, merged),
        pred=lambda mm, dd, pp, rr: pred_coarse(mm, dd, pp, rr),
        note="groups %s (merged so no group is fitted on fewer than 2 observations)" % (merged,))

    candidates["C_smooth"] = dict(
        n_params=2,
        fit=lambda mm, dd, yy, rr: fit_smooth(mm, dd, yy, rr),
        pred=lambda mm, dd, pp, rr: pred_smooth(mm, dd, pp, rr))

    min_per_size = min(counts.values())
    if n >= 24 and min_per_size >= 2:
        best_lam, best_mae = None, None
        for lam in [0.1, 1.0, 10.0, 100.0, 1000.0]:
            p = loo_cv(lambda mm, dd, yy, rr, L=lam: fit_reg(mm, dd, yy, rr, L, sizes_present),
                       lambda mm, dd, pp, rr: pred_reg(mm, dd, pp, rr), m, d, y, r)
            mae = metrics(y, p)["MAE"]
            if best_mae is None or mae < best_mae:
                best_lam, best_mae = lam, mae
        candidates["D_regularised"] = dict(
            n_params=len(sizes_present),
            fit=lambda mm, dd, yy, rr, L=best_lam: fit_reg(mm, dd, yy, rr, L, sizes_present),
            pred=lambda mm, dd, pp, rr: pred_reg(mm, dd, pp, rr),
            note="diagnostic only; lambda=%g chosen by calibration-only LOO CV" % best_lam)
    else:
        print("Model D (size-specific) NOT fitted: %d observations, min %d per size -- "
              "ten effectively independent parameters are not supported by this sample."
              % (n, min_per_size))
        print()

    comparison = []
    fitted = {}
    for name, spec in candidates.items():
        params = spec["fit"](m, d, y, r)
        fitted[name] = params
        train = spec["pred"](m, d, params, r)
        cvp = loo_cv(spec["fit"], spec["pred"], m, d, y, r)
        tr, cv = metrics(y, train), metrics(y, cvp)
        floor_viol = int(np.sum(cvp < m - 1e-9))
        comparison.append(dict(
            model=name, n_params=spec["n_params"], note=spec.get("note", ""),
            parameters=json.dumps(params),
            train_RMSE=round(tr["RMSE"], 6), train_MAE=round(tr["MAE"], 6),
            cv_MAE=round(cv["MAE"], 6), cv_RMSE=round(cv["RMSE"], 6),
            cv_max_abs=round(cv["max_abs"], 6),
            cv_MAE_tasks=round(cv["MAE_tasks"], 4),
            cv_mean_signed=round(cv["mean_signed"], 6),
            cv_under_rate=round(cv["under_rate"], 4), cv_over_rate=round(cv["over_rate"], 4),
            cv_within_1_task=round(cv["within_1_task"], 4),
            cv_within_2_tasks=round(cv["within_2_tasks"], 4),
            cv_floor_violations=floor_viol))

    comparison.sort(key=lambda c: (c["cv_MAE"], c["n_params"]))
    simplest = min(comparison, key=lambda c: c["n_params"])
    best = comparison[0]
    margin = simplest["cv_MAE"] - best["cv_MAE"]
    recommended = simplest["model"] if margin < RESOLUTION else best["model"]

    out = NEW / "surrogate" / ("%s_model_comparison.csv" % args.out_prefix)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(comparison[0].keys())); w.writeheader(); w.writerows(comparison)

    obs = NEW / "surrogate" / ("%s_observations.csv" % args.out_prefix)
    with obs.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["subset_id", "size", "m_S", "d_S", "E_actual_pp", "beta_S"])
        for i in range(n):
            w.writerow([ids[i], int(r[i]), round(float(m[i]), 6), round(float(d[i]), 6),
                        round(float(y[i]), 6), round(float(beta_obs[i]), 6)])

    sb = np.sort(beta_obs)
    diag = dict(experiment="qwen_combination_error_calibration",
                stage="STAGES 7-8 -- beta model fitting and calibration-only cross validation",
                generated_at=datetime.now(timezone.utc).isoformat(),
                n_observations=n, observations_by_size=counts,
                validation_held_out=sorted(held), leakage_check="passed",
                resolution_pp_per_task=RESOLUTION,
                beta_S=dict(min=float(sb[0]), q1=float(np.percentile(sb, 25)),
                            median=float(np.median(sb)), q3=float(np.percentile(sb, 75)),
                            max=float(sb[-1]), mean=float(np.mean(sb)),
                            q75_safe=float(np.percentile(sb, 75)),
                            q90_safe=float(np.percentile(sb, 90))),
                least_squares_beta=fit_global(m, d, y),
                models=comparison, fitted_parameters=fitted,
                simplest_model=simplest["model"], best_cv_model=best["model"],
                cv_MAE_margin=round(margin, 6),
                margin_is_below_resolution=bool(margin < RESOLUTION),
                recommended=recommended,
                selection_rule=("choose the simplest model unless a more complex one improves "
                                "held-out MAE by at least one failed task (1.785714 pp)"))
    (NEW / "surrogate" / ("%s_fit_diagnostics.json" % args.out_prefix)).write_text(json.dumps(diag, indent=2, default=float))

    print("least-squares global beta : %.6f" % diag["least_squares_beta"])
    print("observed beta_S  median %.4f  mean %.4f  Q1 %.4f  Q3 %.4f  min %.4f  max %.4f"
          % (np.median(sb), np.mean(sb), np.percentile(sb, 25), np.percentile(sb, 75), sb[0], sb[-1]))
    print("conservative      Q0.75 %.4f   Q0.90 %.4f" % (np.percentile(sb, 75), np.percentile(sb, 90)))
    print()
    h = "%-14s %3s %10s %10s %9s %9s %9s %9s %7s %7s %6s" % (
        "model", "np", "trainRMSE", "trainMAE", "cvMAE", "cvRMSE", "cvMAX", "cvBias", "<=1tsk", "<=2tsk", "floor")
    print(h); print("-" * len(h))
    for c in comparison:
        print("%-14s %3d %10.4f %10.4f %9.4f %9.4f %9.4f %+9.4f %7.2f %7.2f %6d"
              % (c["model"], c["n_params"], c["train_RMSE"], c["train_MAE"], c["cv_MAE"],
                 c["cv_RMSE"], c["cv_max_abs"], c["cv_mean_signed"],
                 c["cv_within_1_task"], c["cv_within_2_tasks"], c["cv_floor_violations"]))
    print("-" * len(h))
    print()
    print("best held-out MAE : %s (%.4f pp)" % (best["model"], best["cv_MAE"]))
    print("simplest model    : %s (%.4f pp)" % (simplest["model"], simplest["cv_MAE"]))
    print("margin            : %.4f pp = %.2f failed tasks  -> %s"
          % (margin, margin / RESOLUTION,
             "below resolution, keep the simpler model" if margin < RESOLUTION
             else "material, prefer the better model"))
    print("RECOMMENDED       : %s" % recommended)
    print()
    print("comparison: %s" % out)
    print("NOT FINALISED -- awaiting approval before Stage 9/10.")


if __name__ == "__main__":
    main()
