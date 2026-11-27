#!/usr/bin/env python3
# LOCAL-MODEL REPETITION STUDY local_rep03: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/analyse_bench95_ablation_v1.py by build_local_rep_roots.py (2026-11-17); mechanical substitutions only, see PORT_LOG.json. Same prompts, settings, server launch, extractor, evaluator and pass criterion as run 1.
# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/analyse_final91_ablation_v1.py onto the 95-task bench95 ablation
# by port_exec_bench95.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.
# PORTED 2026-10-28 from rq1_final56_ablation_execution_v1/scripts/analyse_final56_ablation_v1.py onto the
# 95-task final_dataset ablation by port_exec_scripts_bench95.py; mechanical
# path/count substitutions only, see PORT_LOG.json.
"""
Stage 19 -- category-level RQ1 analysis for rq1_bench95_ablation_execution_local_rep03.

LINEAGE
  new     : rq1_bench95_ablation_execution_local_rep03/scripts/analyse_bench95_ablation_v1.py
  derived : new analysis.
  changes : n/a

Builds every reporting artifact from the per-category results.jsonl files and
cross-checks each cell against audits/independent_recomputation.csv, which
Stage 18 derived from the primary per-task records. Any disagreement aborts
the analysis rather than being reported.

Baseline note. All 95 source tasks were solved 5/5 by all four models before
ablation, so the baseline for every model-category cell is 95/95 = 100%.
Therefore

    accuracy_drop_pp == ablation_error_percent == 100 x (95 - correct) / 95

and both are reported in PERCENTAGE POINTS, not as relative decreases.

Makes no model calls and executes nothing.
"""

import argparse
import csv
import json
import statistics
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import ablation_kit_v1 as ak

TOTAL = 95

FAILURE_MODES = [
    "syntax_error", "runtime_error", "timeout", "output_mismatch",
    "missing_generation", "evaluator_error",
]

CATEGORY_LABELS = {
    "01_no_import_statements": "Import statements",
    "02_no_global_declarations": "Global declarations",
    "03_no_function_class_signatures": "Function/class signatures",
    "04_no_conditional_headers": "Conditional headers",
    "05_no_loop_headers": "Loop headers",
    "06_no_io_statements": "I/O statements",
    "07_no_return_control_transfer": "Return/control transfer",
    "08_no_assignment_expression_operations": "Assignment/expression",
    "09_no_comments": "Comments",
    "10_no_blank_lines": "Blank lines",
    "11_no_whitespace_formatting": "Whitespace formatting",
}


def write_csv(path, rows, fieldnames=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = fieldnames or list(rows[0])

    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames,
                                extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)

    return path


def main():
    parser = argparse.ArgumentParser(
        description="Category-level RQ1 analysis. No model calls."
    )
    parser.parse_args()

    base_config = ak.load_config("qwen")
    results_dir = Path(base_config["output"]["results_dir"])
    audits_dir = Path(base_config["output"]["audits_dir"])
    results_dir.mkdir(parents=True, exist_ok=True)

    categories = ak.categories(base_config)

    # ---------------------------------------------------------------- load
    long_rows = []

    for family in ak.MODEL_FAMILIES:
        config = ak.load_config(family)

        for category in categories:
            path = ak.evaluation_dir(config, category) / "results.jsonl"
            rows = [json.loads(line) for line in path.open()]

            if len(rows) != TOTAL:
                raise RuntimeError(f"{path}: {len(rows)} rows, expected {TOTAL}")

            long_rows.extend(rows)

    if len(long_rows) != 2090:
        raise RuntimeError(f"{len(long_rows)} long rows, expected 2090")

    keys = {(r["model_family"], r["ablation_variant"], r["task_id"])
            for r in long_rows}

    if len(keys) != 2090:
        raise RuntimeError("composite keys are not unique")

    long_rows.sort(key=lambda r: (
        ak.MODEL_FAMILIES.index(r["model_family"]),
        r["ablation_variant"], r["task_id"],
    ))

    # ------------------------------------------------- cross-check Stage 18
    audited = {}

    with (audits_dir / "independent_recomputation.csv").open() as handle:
        for row in csv.DictReader(handle):
            audited[(row["model_family"], row["ablation_variant"])] = int(
                row["fully_correct"]
            )

    # -------------------------------------------------------------- cells
    cells = {}

    for family in ak.MODEL_FAMILIES:
        for category in categories:
            rows = [r for r in long_rows
                    if r["model_family"] == family
                    and r["ablation_variant"] == category]

            correct = sum(1 for r in rows if r["fully_correct"])

            if audited.get((family, category)) != correct:
                raise RuntimeError(
                    f"{family}/{category}: analysis {correct} disagrees with "
                    f"the Stage 18 audit {audited.get((family, category))}"
                )

            distribution = Counter(r["tests_passed"] for r in rows)
            modes = Counter(r["failure_classification"] for r in rows
                            if not r["fully_correct"])

            cells[(family, category)] = {
                "rows": rows,
                "correct": correct,
                "error": 100.0 * (TOTAL - correct) / TOTAL,
                "accuracy": 100.0 * correct / TOTAL,
                "distribution": distribution,
                "modes": modes,
            }

    # ------------------------------------------------------- long outputs
    long_jsonl = results_dir / "ablation_results_long.jsonl"

    with long_jsonl.open("w", encoding="utf-8") as handle:
        for row in long_rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")

    flat = []

    for row in long_rows:
        outcomes = {f"test_{i}_passed": "" for i in range(1, ak.EXPECTED_TESTS_PER_TASK + 1)}

        for detail in row.get("test_outcomes", []):
            index = detail.get("test_index")
            if index in range(1, ak.EXPECTED_TESTS_PER_TASK + 1):
                outcomes[f"test_{index}_passed"] = bool(detail.get("passed"))

        flat.append({
            "model_name": row["model_name"],
            "model_family": row["model_family"],
            "model_identifier": row["model_identifier"],
            "category_number": row["category_number"],
            "category_name": row["category_name"],
            "ablation_variant": row["ablation_variant"],
            "task_id": row["task_id"],
            "problem_id": row["problem_id"],
            "node_type": row["node_type"],
            "mask_position_bin": row["mask_position_bin"],
            "tests_passed": row["tests_passed"],
            "total_tests": row["total_tests"],
            "fully_correct": row["fully_correct"],
            "syntax_valid": row["syntax_valid"],
            "runtime_error": row["runtime_error"],
            "timeout": row["timeout"],
            "output_mismatch": row["output_mismatch"],
            "failure_classification": row["failure_classification"],
            **outcomes,
            "winning_extraction_candidate": row["winning_extraction_candidate"],
            "extraction_candidates_evaluated":
                row["extraction_candidates_evaluated"],
            "generation_seconds": row["generation_seconds"],
            "evaluation_seconds": row["evaluation_seconds"],
            "prompt_path": row["prompt_path"],
            "prompt_sha256": row["prompt_sha256"],
            "raw_response_path": row["raw_response_path"],
            "completed_program_path": row["completed_program_path"],
            "evaluation_target": row["evaluation_target"],
            "evaluation_target_path": row["evaluation_target_path"],
            "evaluated_against_ablated_code":
                row["evaluated_against_ablated_code"],
            "extracted_completion": row["extracted_completion"],
        })

    long_csv = write_csv(results_dir / "ablation_results_long.csv", flat)

    # ------------------------------------------- 22-row detailed accuracy
    detail_rows = []

    for family in ak.MODEL_FAMILIES:
        for category in categories:
            cell = cells[(family, category)]
            row = {
                "model_name": ak.MODEL_TITLES[family],
                "model_family": family,
                "category_number": int(category.split("_")[0]),
                "category": CATEGORY_LABELS[category],
                "ablation_variant": category,
                "correct": cell["correct"],
                "total": TOTAL,
                "accuracy_percent": round(cell["accuracy"], 2),
                "baseline_accuracy_percent": 100.0,
                "accuracy_drop_pp": round(cell["error"], 2),
                "ablation_error_percent": round(cell["error"], 2),
                "tests_passed_total": sum(r["tests_passed"] for r in cell["rows"]),
                "tests_total": TOTAL * 5,
            }
            for mode in FAILURE_MODES:
                row[mode] = cell["modes"].get(mode, 0)
            detail_rows.append(row)

    accuracy_csv = write_csv(
        results_dir / "category_accuracy_summary.csv", detail_rows
    )

    # ---------------------------------------------- main 11 x 4 wide table
    wide_rows = []

    for category in categories:
        row = {
            "category_number": int(category.split("_")[0]),
            "category": CATEGORY_LABELS[category],
            "ablation_variant": category,
        }
        errors = []

        for family in ak.MODEL_FAMILIES:
            cell = cells[(family, category)]
            row[f"{family}_correct_of_56"] = cell["correct"]
            row[f"{family}_error_percent"] = round(cell["error"], 2)
            errors.append(cell["error"])

        row["mean_error_percent"] = round(statistics.mean(errors), 2)
        row["min_error_percent"] = round(min(errors), 2)
        row["max_error_percent"] = round(max(errors), 2)
        row["error_range_pp"] = round(max(errors) - min(errors), 2)
        wide_rows.append(row)

    error_csv = write_csv(results_dir / "category_error_summary.csv", wide_rows)

    # ----------------------------------------------------- distributions
    dist_rows = []

    for family in ak.MODEL_FAMILIES:
        for category in categories:
            cell = cells[(family, category)]
            row = {
                "model_name": ak.MODEL_TITLES[family],
                "model_family": family,
                "category_number": int(category.split("_")[0]),
                "category": CATEGORY_LABELS[category],
                "ablation_variant": category,
            }
            for k in range(ak.EXPECTED_TESTS_PER_TASK + 1):
                row[f"pass_{k}_of_5"] = cell["distribution"].get(k, 0)
            row["sum_check"] = sum(cell["distribution"].values())
            row["correct_equals_5of5"] = (
                cell["correct"] == cell["distribution"].get(5, 0)
            )
            dist_rows.append(row)

    dist_csv = write_csv(results_dir / "test_pass_distribution.csv", dist_rows)

    # ----------------------------------------------------- failure modes
    mode_rows = []

    for family in ak.MODEL_FAMILIES:
        for category in categories:
            cell = cells[(family, category)]
            row = {
                "model_name": ak.MODEL_TITLES[family],
                "model_family": family,
                "category_number": int(category.split("_")[0]),
                "category": CATEGORY_LABELS[category],
                "ablation_variant": category,
                "failures_total": TOTAL - cell["correct"],
            }
            for mode in FAILURE_MODES:
                row[mode] = cell["modes"].get(mode, 0)
            mode_rows.append(row)

    modes_csv = write_csv(results_dir / "failure_modes.csv", mode_rows)

    # -------------------------------------------------- model comparison
    comparison_rows = []

    for family in ak.MODEL_FAMILIES:
        config = ak.load_config(family)
        rows = [r for r in long_rows if r["model_family"] == family]
        correct = sum(1 for r in rows if r["fully_correct"])
        modes = Counter(r["failure_classification"] for r in rows
                        if not r["fully_correct"])
        errors = [cells[(family, c)]["error"] for c in categories]

        row = {
            "model_name": ak.MODEL_TITLES[family],
            "model_family": family,
            "model_identifier": config["model_identifier"],
            "variants": len(rows),
            "fully_correct": correct,
            "overall_accuracy_percent": round(100.0 * correct / len(rows), 2),
            "baseline_accuracy_percent": 100.0,
            "mean_category_error_pp": round(statistics.mean(errors), 2),
            "median_category_error_pp": round(statistics.median(errors), 2),
            "min_category_error_pp": round(min(errors), 2),
            "max_category_error_pp": round(max(errors), 2),
            "most_damaging_category": CATEGORY_LABELS[
                max(categories, key=lambda c: cells[(family, c)]["error"])],
            "least_damaging_category": CATEGORY_LABELS[
                min(categories, key=lambda c: cells[(family, c)]["error"])],
        }
        for mode in FAILURE_MODES:
            row[mode] = modes.get(mode, 0)
        comparison_rows.append(row)

    comparison_csv = write_csv(
        results_dir / "model_comparison.csv", comparison_rows
    )

    # ------------------------------------------------------- rankings
    rankings = {}

    for family in ak.MODEL_FAMILIES:
        ordered = sorted(categories,
                         key=lambda c: (-cells[(family, c)]["error"], c))
        rankings[ak.MODEL_TITLES[family]] = [
            {
                "rank": i,
                "category": CATEGORY_LABELS[c],
                "ablation_variant": c,
                "correct_of_56": cells[(family, c)]["correct"],
                "ablation_error_percent": round(cells[(family, c)]["error"], 2),
            }
            for i, c in enumerate(ordered, 1)
        ]

    rankings_path = results_dir / "category_rankings.json"
    rankings_path.write_text(
        json.dumps(rankings, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # --------------------------------------- secondary: node type, position
    def stratified(field, path):
        rows = []
        for family in ak.MODEL_FAMILIES:
            for category in categories:
                cell = cells[(family, category)]
                buckets = defaultdict(list)
                for r in cell["rows"]:
                    buckets[r[field]].append(r)
                row = {
                    "model_name": ak.MODEL_TITLES[family],
                    "model_family": family,
                    "category_number": int(category.split("_")[0]),
                    "category": CATEGORY_LABELS[category],
                    "ablation_variant": category,
                }
                for bucket in sorted(buckets):
                    sub = buckets[bucket]
                    ok = sum(1 for r in sub if r["fully_correct"])
                    row[f"{bucket}_correct"] = ok
                    row[f"{bucket}_total"] = len(sub)
                    row[f"{bucket}_accuracy_percent"] = round(
                        100.0 * ok / len(sub), 2)
                rows.append(row)
        return write_csv(path, rows)

    node_csv = stratified("node_type", results_dir / "node_type_breakdown.csv")
    position_csv = stratified(
        "mask_position_bin", results_dir / "mask_position_breakdown.csv"
    )

    # ---------------------------------------------------------- printing
    print("=" * 118)
    print("RQ1 MAIN RESULT -- single-category context ablation, 95 common-solved tasks")
    print("=" * 118)
    print("Baseline for every cell is 95/95 = 100%, so error % equals the "
          "accuracy drop in percentage points.")
    print()
    header = (f"{'Category':<28}"
              + "".join(f"{fam:>13}{'Err%':>8}" for fam in ak.MODEL_FAMILIES))
    print(header)
    print("-" * 118)

    for row in wide_rows:
        print(f"{row['category']:<28}"
              + "".join(f"{row[f'{fam}_correct_of_56']:>10}/95"
                        f"{row[f'{fam}_error_percent']:>8.2f}"
                        for fam in ak.MODEL_FAMILIES))

    print("-" * 118)
    totals = []

    for family in ak.MODEL_FAMILIES:
        correct = sum(cells[(family, c)]["correct"] for c in categories)
        totals.append((correct, 100.0 * (1045 - correct) / 1045))

    print(f"{'OVERALL (1045 variants)':<28}"
          + "".join(f"{c:>9}/1045{e:>8.2f}" for c, e in totals))
    print()

    print("=" * 78)
    print("CROSS-MODEL CATEGORY SUMMARY (descriptive)")
    print("=" * 78)
    print(f"  {'Category':<28}{'mean':>8}{'min':>8}{'max':>8}{'range':>8}")

    for row in sorted(wide_rows, key=lambda r: -r["mean_error_percent"]):
        print(f"  {row['category']:<28}{row['mean_error_percent']:>8.2f}"
              f"{row['min_error_percent']:>8.2f}{row['max_error_percent']:>8.2f}"
              f"{row['error_range_pp']:>8.2f}")

    print()
    print("=" * 78)
    print("PER-MODEL CATEGORY RANKING (most to least damaging)")
    print("=" * 78)

    for family in ak.MODEL_FAMILIES:
        print()
        print(f"  {ak.MODEL_TITLES[family]}")
        for entry in rankings[ak.MODEL_TITLES[family]]:
            print(f"    {entry['rank']:>2}. {entry['category']:<28}"
                  f"{entry['correct_of_56']:>3}/95  "
                  f"{entry['ablation_error_percent']:>6.2f}%")

    print()
    print("=" * 78)
    print("FAILURE MODES BY MODEL (all 1045 variants)")
    print("=" * 78)
    print(f"  {'model':<24}{'syntax':>8}{'runtime':>9}{'timeout':>9}"
          f"{'mismatch':>10}{'other':>7}")

    for row in comparison_rows:
        other = row["missing_generation"] + row["evaluator_error"]
        print(f"  {row['model_name']:<24}{row['syntax_error']:>8}"
              f"{row['runtime_error']:>9}{row['timeout']:>9}"
              f"{row['output_mismatch']:>10}{other:>7}")

    print()
    print("outputs:")
    for path in [long_jsonl, long_csv, accuracy_csv, error_csv, dist_csv,
                 modes_csv, comparison_csv, rankings_path, node_csv,
                 position_csv]:
        print(" ", path)

    print()
    print(f"written (UTC): {datetime.now(timezone.utc).isoformat()}")
    print("model calls: 0 | tests executed: 0")

    return 0


if __name__ == "__main__":
    sys.exit(main())
