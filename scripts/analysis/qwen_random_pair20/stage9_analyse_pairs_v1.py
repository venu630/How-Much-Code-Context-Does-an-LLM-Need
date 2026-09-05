#!/usr/bin/env python3
"""
STAGE 9 -- pair errors, implied beta, and the size-2 summary.

NEW script. Every input is a machine-readable artifact produced by an earlier
stage; nothing is transcribed.

  correct_S     recounted from the 616 task-level evaluation rows
  E_actual(S)   100 * (1 - correct_S / 56)
  m_S           min(e_i, e_j)          from the frozen Stage 3 sample manifest
  d_S           e_i + e_j - m_S        (== max(e_i, e_j) for |S| = 2)
  beta_S        (E_actual(S) - m_S) / d_S,  defined only when d_S > 0
  F_S           E_actual(S) - m_S      (the minimum-anchor difference)

MINIMUM-ANCHOR POLICY (brief section 26). If E_actual < m_S the observation is
PRESERVED: beta is still computed when d_S > 0, the resulting negative value is
recorded as-is, and the pair is flagged floor_violation=true. Nothing is clipped
to zero, discarded, resampled or regenerated. This experiment is descriptive.

BETA POLICY. No clipping at 0 or 1. beta_defined is false only when d_S == 0, in
which case beta_S is left empty and never imputed; the count of defined values is
reported separately from n.

QUANTILES. numpy.percentile(values, q, method="linear") for Q1, median and Q3,
recorded as quantile_method for reproducibility. The same convention is used for
every quantile in this experiment.

Token quantities are JOINED from the Stage 5 measurement; none is recomputed
here, and the additive prediction never substitutes for the actual measurement.

No model call. No evaluation. No optimisation, no surrogate fitting, no
higher-order combinations.
"""
import csv
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
NEW = DA / "qwen_random_pair20"

sys.path.insert(0, str(NEW / "scripts"))
sys.dont_write_bytecode = True

import pair_kit_v1 as pk       # noqa: E402

LONG = NEW / "evaluated_outputs/qwen_pair_evaluation_long_v1.csv"
TOKENS = NEW / "token_counts/pair_token_summary.csv"
SAMPLE = NEW / "manifests/random_11_pairs_seed42.csv"

N_TASKS = 56
N_PAIRS = 11
QUANTILE_METHOD = "linear"


def truthy(v):
    return str(v).strip().lower() in ("1", "true", "yes", "t")


def main():
    problems = []

    def require(cond, msg):
        if not cond:
            problems.append(msg)
            print("  [FAIL] %s" % msg)

    # ---- inputs -------------------------------------------------------------
    sample = {r["pair_id"]: r for r in csv.DictReader(SAMPLE.open())}
    require(len(sample) == N_PAIRS, "sample holds %d pairs" % len(sample))

    tokens = {r["pair_id"]: r for r in csv.DictReader(TOKENS.open())}
    require(set(tokens) == set(sample), "token summary pair set != sample")

    correct = Counter()
    total = Counter()
    gen_err = Counter()
    eval_err = Counter()
    gen_count = Counter()
    for r in csv.DictReader(LONG.open()):
        pid = r["pair_id"]
        require(pid in sample, "evaluation row for unsampled pair %s" % pid)
        total[pid] += 1
        gen_count[pid] += 1
        # recount 5-of-5 from the per-test booleans rather than trusting the flag
        n_pass = sum(truthy(r["test_%d_passed" % k]) for k in range(1, 6))
        if n_pass == 5:
            correct[pid] += 1
        if r["failure_classification"] == "missing_generation" or truthy(r["generation_failure"]):
            gen_err[pid] += 1
        if r["failure_classification"] == "evaluator_error" or truthy(r["evaluator_error"]):
            eval_err[pid] += 1

    # ---- per pair -----------------------------------------------------------
    rows = []
    for pid, srow in sorted(sample.items(), key=lambda kv: int(kv[1]["sample_order"])):
        tk = tokens[pid]
        n = total[pid]
        require(n == N_TASKS, "%s: %d evaluations, expected %d" % (pid, n, N_TASKS))

        c = correct[pid]
        e_i, e_j = float(srow["e_i"]), float(srow["e_j"])
        m_S, d_S = float(srow["m_S"]), float(srow["d_S"])
        require(abs(m_S - min(e_i, e_j)) < 1e-12, "%s: m_S" % pid)
        require(abs(d_S - (e_i + e_j - m_S)) < 1e-12, "%s: d_S" % pid)

        E = 100.0 * (1.0 - c / N_TASKS)
        F = E - m_S
        beta_defined = d_S > 0
        beta = ((E - m_S) / d_S) if beta_defined else None
        violation = E < m_S

        rows.append({
            "sample_order": int(srow["sample_order"]),
            "pair_id": pid,
            "category_i": srow["category_i"],
            "category_j": srow["category_j"],
            "category_i_name": srow["category_i_name"],
            "category_j_name": srow["category_j_name"],
            "e_i": e_i,
            "e_j": e_j,
            "m_S": m_S,
            "d_S": d_S,
            "correct": c,
            "total_tasks": N_TASKS,
            "failed_tasks": N_TASKS - c,
            "actual_error_pp": E,
            "beta_defined": beta_defined,
            "beta_S": beta if beta_defined else "",
            "floor_difference_pp": F,
            "floor_violation": violation,
            "baseline_qwen_tokens": int(tk["baseline_qwen_tokens"]),
            "ablated_pair_tokens": int(tk["ablated_pair_tokens"]),
            "actual_tokens_removed": int(tk["actual_tokens_removed"]),
            "actual_token_reduction_pct": float(tk["actual_token_reduction_pct"]),
            "predicted_additive_tokens_removed": int(tk["predicted_additive_tokens_removed"]),
            "token_additivity_residual": int(tk["token_additivity_residual"]),
            "generation_count": gen_count[pid],
            "generation_errors": gen_err[pid],
            "evaluation_errors": eval_err[pid],
        })

    require(len(rows) == N_PAIRS, "produced %d result rows" % len(rows))

    out_dir = NEW / "analysis"
    out_dir.mkdir(parents=True, exist_ok=True)
    cols = ["sample_order", "pair_id", "category_i", "category_j", "category_i_name",
            "category_j_name", "e_i", "e_j", "m_S", "d_S", "correct", "total_tasks",
            "failed_tasks", "actual_error_pp", "beta_defined", "beta_S",
            "floor_difference_pp", "floor_violation", "baseline_qwen_tokens",
            "ablated_pair_tokens", "actual_tokens_removed", "actual_token_reduction_pct",
            "predicted_additive_tokens_removed", "token_additivity_residual",
            "generation_count", "generation_errors", "evaluation_errors"]
    with (out_dir / "qwen_random_11_pairs_results.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader(); w.writerows(rows)

    # ---- beta summary -------------------------------------------------------
    betas = [r["beta_S"] for r in rows if r["beta_defined"]]
    n_defined = len(betas)
    arr = np.array(betas, dtype=float)

    def q(p):
        return float(np.percentile(arr, p, method=QUANTILE_METHOD))

    dist = {
        "n_sampled": len(rows),
        "n_beta_defined": n_defined,
        "n_beta_undefined": len(rows) - n_defined,
        "minimum": float(arr.min()),
        "Q1": q(25),
        "median": q(50),
        "Q3": q(75),
        "maximum": float(arr.max()),
        "mean": float(arr.mean()),
        "quantile_method": "numpy linear percentile",
    }

    with (out_dir / "qwen_random_pair_beta_by_size.csv").open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["subset_size", "n", "n_beta_defined", "mean_beta_S", "median_beta_S", "values"])
        w.writerow([2, len(rows), n_defined, dist["mean"], dist["median"],
                    " ".join("%.6f" % b for b in betas)])

    # ---- token summary ------------------------------------------------------
    rem = np.array([r["actual_tokens_removed"] for r in rows], dtype=float)
    pct = np.array([r["actual_token_reduction_pct"] for r in rows], dtype=float)
    res = np.array([r["token_additivity_residual"] for r in rows], dtype=float)

    def stats(a):
        return {"mean": float(a.mean()),
                "median": float(np.percentile(a, 50, method=QUANTILE_METHOD)),
                "minimum": float(a.min()), "maximum": float(a.max())}

    token_summary = {
        "actual_tokens_removed": stats(rem),
        "actual_token_reduction_pct": stats(pct),
        "token_additivity_residual": stats(res),
        "quantile_method": "numpy linear percentile",
        "note": ("actual measurements from the materialised pairwise sources; the additive "
                 "prediction is diagnostic and never substitutes for the actual measurement"),
    }
    with (out_dir / "qwen_random_pair_token_summary.csv").open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["metric", "mean", "median", "minimum", "maximum"])
        for k in ("actual_tokens_removed", "actual_token_reduction_pct", "token_additivity_residual"):
            s = token_summary[k]
            w.writerow([k, s["mean"], s["median"], s["minimum"], s["maximum"]])

    # ---- minimum-anchor check ----------------------------------------------
    viol = [r for r in rows if r["floor_violation"]]
    at_floor = [r for r in rows if abs(r["floor_difference_pp"]) < 1e-12]
    anchor = {
        "pairs_checked": len(rows),
        "violations": len(viol),
        "violating_pairs": [{"pair_id": r["pair_id"], "E_actual_pp": r["actual_error_pp"],
                             "m_S": r["m_S"], "floor_difference_pp": r["floor_difference_pp"],
                             "beta_S": r["beta_S"]} for r in viol],
        "pairs_exactly_at_the_anchor": [r["pair_id"] for r in at_floor],
        "policy": ("a violation is preserved, not clipped, discarded, resampled or "
                   "regenerated; the implied negative beta is recorded when d_S > 0"),
    }

    meta = {
        "experiment": "qwen_random_pair20",
        "stage": "STAGE 9 -- pair errors, implied beta, size-2 summary",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "model": "Qwen3-Coder-Next Q8_0",
        "definitions": {
            "E_actual": "100 * (1 - correct_S / 56)",
            "m_S": "min(e_i, e_j)",
            "d_S": "e_i + e_j - m_S",
            "beta_S": "(E_actual - m_S) / d_S, defined only when d_S > 0",
            "F_S": "E_actual - m_S",
            "resolution_pp_per_task": 100.0 / N_TASKS,
            "beta_clipping_applied": False,
            "negative_beta_preserved": True,
            "beta_imputed_when_undefined": False,
        },
        "beta_by_size": [{"subset_size": 2, "n": len(rows), "n_beta_defined": n_defined,
                          "mean_beta_S": dist["mean"], "median_beta_S": dist["median"],
                          "values": betas}],
        "beta_distribution": dist,
        "token_summary": token_summary,
        "minimum_anchor_check": anchor,
        "problems": problems,
        "n_problems": len(problems),
        "result": "PASS" if not problems else "FAIL",
    }
    (out_dir / "qwen_random_pair_analysis_metadata.json").write_text(json.dumps(meta, indent=2) + "\n")

    # ---- report -------------------------------------------------------------
    print("DETAILED PAIR RESULTS")
    hdr = ("ord pair_id  cat_i_name / cat_j_name                              e_i     e_j     m_S"
           "     d_S   corr/56 fail  E_act    beta_S   F_S    viol   T_act  R_act%")
    print(hdr); print("-" * len(hdr))
    for r in rows:
        print("%3d %-7s  %-44s %7.4f %7.4f %7.4f %7.4f  %2d/56  %3d %8.4f %8.4f %7.4f %-5s %6d %7.4f"
              % (r["sample_order"], r["pair_id"],
                 "%s+%s" % (r["category_i_name"], r["category_j_name"]),
                 r["e_i"], r["e_j"], r["m_S"], r["d_S"], r["correct"], r["failed_tasks"],
                 r["actual_error_pp"], r["beta_S"], r["floor_difference_pp"],
                 str(r["floor_violation"]), r["actual_tokens_removed"],
                 r["actual_token_reduction_pct"]))
    print()
    print("MAIN BETA SUMMARY (size 2 only)")
    print("  |S|  n   n_defined   mean beta_S   median beta_S")
    print("   2  %2d      %2d        %9.6f     %9.6f" % (len(rows), n_defined, dist["mean"], dist["median"]))
    print("  values: %s" % " ".join("%.4f" % b for b in betas))
    print()
    print("BETA DISTRIBUTION  (quantile_method = numpy linear percentile)")
    for k in ("n_sampled", "n_beta_defined", "minimum", "Q1", "median", "Q3", "maximum", "mean"):
        v = dist[k]
        print("  %-16s %s" % (k, ("%.6f" % v) if isinstance(v, float) else v))
    print()
    print("TOKEN REDUCTION SUMMARY")
    for k in ("actual_tokens_removed", "actual_token_reduction_pct", "token_additivity_residual"):
        s = token_summary[k]
        print("  %-30s mean %12.4f  median %12.4f  min %12.4f  max %12.4f"
              % (k, s["mean"], s["median"], s["minimum"], s["maximum"]))
    print()
    print("MINIMUM-ANCHOR CHECK")
    print("  pairs checked                : %d" % anchor["pairs_checked"])
    print("  E_actual < m_S (violations)  : %d" % anchor["violations"])
    for v in anchor["violating_pairs"]:
        print("     %s  E_actual %.4f < m_S %.4f  (F_S %.4f, beta %.6f)"
              % (v["pair_id"], v["E_actual_pp"], v["m_S"], v["floor_difference_pp"], v["beta_S"]))
    print("  pairs exactly at the anchor  : %s" % (anchor["pairs_exactly_at_the_anchor"] or "none"))
    print()
    print("problems: %d" % len(problems))
    print("STAGE 9: %s" % meta["result"])
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
