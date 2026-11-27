#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/join_token_reduction_v1.py by build_model_study_bench.py (execution)
# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/join_token_reduction_v1.py onto the 309-task bench_claude309 ablation
# by port_exec_bench_claude309.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.
# PORTED 2026-10-28 from rq1_final56_ablation_execution_v1/scripts/join_token_reduction_v1.py onto the
# 309-task final_dataset ablation by port_exec_scripts_bench_claude309.py; mechanical
# path/count substitutions only, see PORT_LOG.json.
"""
Stage 20 -- join the validated token-reduction results with RQ1 ablation error.

LINEAGE
  new     : rq1_bench_claude309_ablation_execution_v1/scripts/join_token_reduction_v1.py
  derived : new join.
  changes : n/a

Neither experiment is recomputed. Token figures are read verbatim from the
completed, PASS-verified token-count experiment

    ablation_dataset/token_counts_v1/results/category_token_summary.csv

and error figures from this experiment's own

    results/category_accuracy_summary.csv

The two are joined on (model_family, category_number). Both sides carry 44
rows -- 1 model x 11 categories -- so the join is one-to-one and is asserted
to be so.

INTERPRETATION. Token reduction is measured on the model-visible Python source
only; the prompt wrapper and the problem description are excluded, so the
reduction in the full prompt is smaller than the figures below. The
cost/benefit ratio is error percentage points per 1% of visible code tokens
saved. It is descriptive: the categories are not interchangeable knobs, and a
category that removes few tokens can still be indispensable.

Makes no model calls and executes nothing.
"""

import argparse
import csv
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import ablation_kit_v1 as ak

TOKEN_SUMMARY = (
    ak.ABLATION_ROOT / "token_counts_v1" / "results" / "category_token_summary.csv"
)


def pearson(xs, ys):
    if len(xs) < 3:
        return None
    mx, my = statistics.mean(xs), statistics.mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = (sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)) ** 0.5
    return num / den if den else None


def spearman(xs, ys):
    def rank(values):
        order = sorted(range(len(values)), key=lambda i: values[i])
        ranks = [0.0] * len(values)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
                j += 1
            shared = (i + j) / 2 + 1
            for k in range(i, j + 1):
                ranks[order[k]] = shared
            i = j + 1
        return ranks

    return pearson(rank(xs), rank(ys))


def main():
    parser = argparse.ArgumentParser(
        description="Join token reduction with ablation error. No model calls."
    )
    parser.parse_args()

    config = ak.load_config(ak.MODEL_FAMILIES[0])
    results_dir = Path(config["output"]["results_dir"])

    if not TOKEN_SUMMARY.exists():
        raise FileNotFoundError(
            f"token-count artifacts not found: {TOKEN_SUMMARY}"
        )

    tokens = {}

    with TOKEN_SUMMARY.open() as handle:
        for row in csv.DictReader(handle):
            key = (row["model_family"], int(row["category_number"]))
            if key in tokens:
                raise RuntimeError(f"duplicate token row for {key}")
            tokens[key] = row

    errors = {}

    with (results_dir / "category_accuracy_summary.csv").open() as handle:
        for row in csv.DictReader(handle):
            key = (row["model_family"], int(row["category_number"]))
            if key in errors:
                raise RuntimeError(f"duplicate error row for {key}")
            errors[key] = row

    if len(tokens) != 44 or len(errors) != 44:
        raise RuntimeError(
            f"expected 44 rows each, got tokens={len(tokens)} errors={len(errors)}"
        )

    if set(tokens) != set(errors):
        raise RuntimeError("join keys differ between the two experiments")

    joined = []

    for key in sorted(errors, key=lambda k: (ak.MODEL_FAMILIES.index(k[0]), k[1])):
        token_row = tokens[key]
        error_row = errors[key]

        reduction = float(token_row["aggregate_reduction_percent"])
        error = float(error_row["ablation_error_percent"])

        joined.append({
            "model_name": error_row["model_name"],
            "model_family": key[0],
            "category_number": key[1],
            "category": error_row["category"],
            "ablation_variant": error_row["ablation_variant"],
            "tasks": int(token_row["tasks"]),
            "baseline_tokens": int(token_row["sum_baseline_tokens"]),
            "ablated_tokens": int(token_row["sum_ablated_tokens"]),
            "tokens_removed": int(token_row["total_tokens_removed"]),
            "token_reduction_percent": round(reduction, 3),
            "mean_task_reduction_percent": round(
                float(token_row["mean_reduction_percent"]), 3),
            "correct_of_56": int(error_row["correct"]),
            "ablation_error_percent": round(error, 2),
            "error_pp_per_percent_token_saved": (
                round(error / reduction, 2) if reduction > 0 else None
            ),
        })

    out_path = results_dir / "token_reduction_vs_error.csv"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with out_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(joined[0]))
        writer.writeheader()
        writer.writerows(joined)

    print("=" * 104)
    print("RQ1 / RQ2 JOIN -- token reduction vs ablation-induced error")
    print("=" * 104)
    print(f"token source : {TOKEN_SUMMARY}")
    print(f"error source : {results_dir / 'category_accuracy_summary.csv'}")
    print("join         : (model_family, category_number), 44 x 44, one-to-one")
    print("neither experiment was recomputed")
    print()
    print("Token reduction is measured on the model-visible Python source only.")
    print()

    for family in ak.MODEL_FAMILIES:
        rows = [r for r in joined if r["model_family"] == family]
        print(f"  {ak.MODEL_TITLES[family]}")
        print(f"    {'Category':<28}{'Tok red %':>10}{'Error %':>9}"
              f"{'Error pp per 1% saved':>23}")

        for row in sorted(rows, key=lambda r: r["category_number"]):
            ratio = row["error_pp_per_percent_token_saved"]
            print(f"    {row['category']:<28}"
                  f"{row['token_reduction_percent']:>10.2f}"
                  f"{row['ablation_error_percent']:>9.2f}"
                  f"{(f'{ratio:.2f}' if ratio is not None else 'n/a'):>23}")

        xs = [r["token_reduction_percent"] for r in rows]
        ys = [r["ablation_error_percent"] for r in rows]
        print(f"    {'':<28}{'':>10}{'':>9}"
              f"{'pearson r = %.3f  spearman = %.3f' % (pearson(xs, ys), spearman(xs, ys)):>23}")
        print()

    xs = [r["token_reduction_percent"] for r in joined]
    ys = [r["ablation_error_percent"] for r in joined]
    print("  pooled across all 44 cells:  "
          f"pearson r = {pearson(xs, ys):.3f}   spearman = {spearman(xs, ys):.3f}")
    print()
    print("  Descriptive only. The categories are not interchangeable knobs, and")
    print("  a category that removes few tokens can still be indispensable.")
    print()
    print("output:", out_path)

    return 0


if __name__ == "__main__":
    sys.exit(main())
