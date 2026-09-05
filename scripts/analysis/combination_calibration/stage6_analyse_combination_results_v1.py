#!/usr/bin/env python3
"""
STAGE 6 -- per-combination results, beta observations and floor diagnostics.

Consumes the offline evaluation long table and produces, per measured subset:

    correct / 56
    E_actual(S) = 100 * (1 - correct/56)          task-level percentage points
    m_S, d_S                                       from the atomic table
    beta_S = (E_actual - m_S) / d_S                only when d_S > 0
    floor_difference F_S = E_actual - m_S
    floor_violation flag and its magnitude in pp and in failed tasks
    T_pred(S) additive, T_actual(S) measured, and the additivity residual

Section 13: when d_S = 0 the implied beta is undefined. It is recorded as
beta_defined = false and NEVER imputed, defaulted to zero, or dropped silently.

Section 12: the minimum anchor is a model-class assumption, not a law. Any
subset with E_actual(S) < m_S is reported explicitly, with the magnitude in
both percentage points and equivalent failed tasks, and the script exits
non-zero so the workflow stops before the surrogate is used for optimization.

Resolution: with 56 tasks one failed task is 100/56 = 1.785714 pp. Differences
smaller than that are not resolvable and are flagged as such.

No model is called. No benchmark program or test is executed here.
"""
import argparse, csv, json, math, sys
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
NEW = DA / "qwen_combination_error_calibration"

N_TASKS = 56
RESOLUTION = 100.0 / N_TASKS


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", required=True)
    ap.add_argument("--long", default=None)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    long_path = Path(args.long) if args.long else \
        NEW / args.batch / ("qwen_%s_evaluation_long_v1.csv" % args.batch)
    rows = list(csv.DictReader(long_path.open()))

    feats = {r["subset_id"]: r for r in csv.DictReader(
        (NEW / "subset_space/qwen_all_subset_features_v2.csv").open())}
    build = {r["subset_id"]: r for r in csv.DictReader(
        (NEW / args.batch / ("qwen_%s_combination_build_summary.csv" % args.batch)).open())}
    tcorr = {int(r["category_number"]): int(r["t_i_corrected"]) for r in csv.DictReader(
        (NEW / "atomic/qwen_atomic_metrics_token_corrected_v2.csv").open())}
    BASELINE = 54924

    by_subset = {}
    for r in rows:
        by_subset.setdefault(r["subset_id"], []).append(r)

    out, violations = [], []
    for sid in sorted(by_subset):
        rs = by_subset[sid]
        if len(rs) != N_TASKS:
            raise RuntimeError("%s: %d rows, expected %d" % (sid, len(rs), N_TASKS))
        if len(set(x["task_id"] for x in rs)) != N_TASKS:
            raise RuntimeError("%s: duplicate task ids" % sid)

        flag = sum(1 for x in rs if x["fully_correct"].strip().lower() in ("true", "1"))
        five = sum(1 for x in rs if int(x["tests_passed"]) == 5)
        if flag != five:
            raise RuntimeError("%s: fully_correct disagrees with tests_passed==5" % sid)
        correct = five
        e_act = 100.0 * (1 - correct / N_TASKS)

        f = feats[sid]
        cats = [int(c) for c in f["category_ids"].split("+")]
        m = float(f["m_S"]); d = float(f["d_S"]); ssum = float(f["sum_error_pp"])

        beta_defined = d > 1e-9
        beta = ((e_act - m) / d) if beta_defined else ""
        F = e_act - m
        violation = F < -1e-9

        b = build[sid]
        t_act = int(b["T_actual_tokens"])
        t_pred = sum(tcorr[c] for c in cats)

        rec = dict(
            subset_id=sid, batch=args.batch,
            categories=f["category_ids"], category_names=f["category_names"],
            size=int(f["cardinality"]),
            correct_of_56=correct, failed_of_56=N_TASKS - correct,
            E_actual_pp=round(e_act, 6),
            m_S=round(m, 6), sum_error_pp=round(ssum, 6), d_S=round(d, 6),
            beta_defined=bool(beta_defined),
            beta_S=(round(beta, 6) if beta_defined else ""),
            floor_difference_pp=round(F, 6),
            floor_difference_tasks=round(F / RESOLUTION, 4),
            floor_violation=bool(violation),
            floor_violation_magnitude_pp=(round(-F, 6) if violation else 0.0),
            floor_violation_tasks=(round(-F / RESOLUTION, 4) if violation else 0.0),
            below_resolution=bool(abs(F) < RESOLUTION),
            T_pred_tokens=t_pred,
            T_pred_percent=round(100.0 * t_pred / BASELINE, 6),
            T_actual_tokens=t_act,
            T_actual_percent=round(100.0 * t_act / BASELINE, 6),
            delta_T_tokens=t_act - t_pred,
            delta_T_percent_of_pred=round(100.0 * (t_act - t_pred) / t_pred, 6) if t_pred else "",
            syntax_error=sum(1 for x in rs if x["failure_classification"] == "syntax_error"),
            runtime_error=sum(1 for x in rs if x["failure_classification"] == "runtime_error"),
            timeout=sum(1 for x in rs if x["failure_classification"] == "timeout"),
            output_mismatch=sum(1 for x in rs if x["failure_classification"] == "output_mismatch"),
            missing_generation=sum(1 for x in rs if x["failure_classification"] == "missing_generation"),
            evaluator_error=sum(1 for x in rs if x["failure_classification"] == "evaluator_error"),
        )
        out.append(rec)
        if violation:
            violations.append(rec)

    out.sort(key=lambda r: (r["size"], r["subset_id"]))
    out_path = Path(args.out) if args.out else \
        NEW / args.batch / ("qwen_%s_combination_results_v1.csv" % args.batch)
    with out_path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)

    betas = [r["beta_S"] for r in out if r["beta_defined"]]
    undef = [r["subset_id"] for r in out if not r["beta_defined"]]
    meta = dict(experiment="qwen_combination_error_calibration",
                stage="STAGE 6 -- combination results and beta observations",
                batch=args.batch, generated_at=datetime.now(timezone.utc).isoformat(),
                n_subsets=len(out), tasks_per_subset=N_TASKS,
                total_generations=len(out) * N_TASKS,
                resolution_pp_per_task=RESOLUTION,
                beta_defined_count=len(betas), beta_undefined_subsets=undef,
                beta_min=min(betas) if betas else None, beta_max=max(betas) if betas else None,
                beta_mean=round(sum(betas) / len(betas), 6) if betas else None,
                beta_median=round(sorted(betas)[len(betas) // 2], 6) if betas else None,
                floor_violations=len(violations),
                floor_violation_subsets=[v["subset_id"] for v in violations],
                evaluator_errors=sum(r["evaluator_error"] for r in out),
                missing_generations=sum(r["missing_generation"] for r in out),
                result="FLOOR VIOLATION" if violations else "PASS")
    (NEW / "audits" / ("stage6_results_%s_v1.json" % args.batch)).write_text(json.dumps(meta, indent=2))

    h = ("%-7s %-4s %-28s %5s %9s %8s %9s %8s %9s %6s %9s %8s"
         % ("id", "|S|", "categories", "ok", "E_act", "m_S", "d_S", "beta_S", "F_S(pp)", "viol", "dT", "dT%"))
    print(h); print("-" * len(h))
    for r in out:
        print("%-7s %-4d %-28s %2d/56 %9.4f %8.4f %9.4f %8s %9.4f %6s %9d %8s"
              % (r["subset_id"], r["size"], r["categories"], r["correct_of_56"],
                 r["E_actual_pp"], r["m_S"], r["d_S"],
                 ("%.4f" % r["beta_S"]) if r["beta_defined"] else "UNDEF",
                 r["floor_difference_pp"], "YES" if r["floor_violation"] else "-",
                 r["delta_T_tokens"],
                 ("%+.2f" % r["delta_T_percent_of_pred"]) if r["delta_T_percent_of_pred"] != "" else ""))
    print("-" * len(h))
    print()
    print("subsets measured        : %d   generations: %d" % (len(out), len(out) * N_TASKS))
    print("resolution              : %.6f pp per failed task" % RESOLUTION)
    print("beta defined            : %d of %d   (undefined: %s)"
          % (len(betas), len(out), undef or "none"))
    if betas:
        sb = sorted(betas)
        q = lambda p: sb[min(len(sb) - 1, int(p * (len(sb) - 1)))]
        print("beta_S  min %.4f  Q1 %.4f  median %.4f  Q3 %.4f  max %.4f  mean %.4f"
              % (sb[0], q(0.25), q(0.5), q(0.75), sb[-1], sum(sb) / len(sb)))
        print("beta_S  below 1: %d   at/above 1: %d" % (sum(1 for x in sb if x < 1), sum(1 for x in sb if x >= 1)))
    print("evaluator errors        : %d" % meta["evaluator_errors"])
    print("missing generations     : %d" % meta["missing_generations"])
    print("FLOOR VIOLATIONS        : %d" % len(violations))
    for v in violations:
        print("   %s  E_actual %.4f < m_S %.4f   by %.4f pp (%.2f tasks)"
              % (v["subset_id"], v["E_actual_pp"], v["m_S"],
                 v["floor_violation_magnitude_pp"], v["floor_violation_tasks"]))
    print()
    print("results: %s" % out_path)
    print("STAGE 6 (%s): %s" % (args.batch, meta["result"]))
    sys.exit(2 if violations else 0)


if __name__ == "__main__":
    main()
