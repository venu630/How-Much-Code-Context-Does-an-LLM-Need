#!/usr/bin/env python3
# LOCAL-MODEL REPETITION STUDY local_rep02: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/audit_evaluation_integrity_v1.py by build_local_rep_roots.py (2026-11-17); mechanical substitutions only, see PORT_LOG.json. Same prompts, settings, server launch, extractor, evaluator and pass criterion as run 1.
# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/audit_evaluation_integrity_v1.py onto the 95-task bench95 ablation
# by port_exec_bench95.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.
# PORTED 2026-10-28 from rq1_final56_ablation_execution_v1/scripts/audit_evaluation_integrity_v1.py onto the
# 95-task final_dataset ablation by port_exec_scripts_bench95.py; mechanical
# path/count substitutions only, see PORT_LOG.json.
"""
Stage 18 -- evaluation integrity audit for rq1_bench95_ablation_execution_local_rep02.

LINEAGE
  new     : rq1_bench95_ablation_execution_local_rep02/scripts/audit_evaluation_integrity_v1.py
  derived : new audit, independent of the evaluation driver's own reporting.
  changes : n/a

INDEPENDENCE. This audit reads the PRIMARY artifacts only: the per-task
offline_screening_result.json files written by the frozen
evaluate_kit.process_one. It recomputes every count, distribution, failure
mode and percentage from those, then compares its own numbers against the
results.jsonl and summary.json files my evaluation wrapper produced. A
disagreement between the two is reported as a failure rather than resolved
silently, so the wrapper cannot flatter itself.

PROOF OF EVALUATION TARGET. For every unit the audit re-derives the completed
program from the ORIGINAL benchmark masked.py plus the stored winning
fragment, using the frozen replace_mask_line, and compares it byte for byte
with the program that was actually executed. A unit whose executed program
cannot be reproduced from the original masked.py would be caught here. This
is a positive proof, not an assertion about a path string.

Makes no model calls, runs no tests, regenerates nothing.
"""

import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import ablation_kit_v1 as ak

driver = ak.load_kit_module("evaluate_kit.py", "kit_evaluate_kit")

FAILURE_MODES = [
    "syntax_error", "runtime_error", "timeout", "output_mismatch",
    "missing_generation", "evaluator_error",
]


def main():
    parser = argparse.ArgumentParser(
        description="Independent evaluation integrity audit. No model calls."
    )
    parser.add_argument("--out", default=None)
    opts = parser.parse_args()

    base_config = ak.load_config("qwen")
    audits_dir = Path(base_config["output"]["audits_dir"])
    results_dir = Path(base_config["output"]["results_dir"])
    audits_dir.mkdir(parents=True, exist_ok=True)
    results_dir.mkdir(parents=True, exist_ok=True)

    out_path = Path(opts.out) if opts.out else (
        audits_dir / "evaluation_integrity_report.txt"
    )

    extractor, _ = driver.load_extractor()
    categories = ak.categories(base_config)

    expected = {}
    for category in categories:
        for row in ak.build_run_rows(category, verify=False, verify_tests=False):
            expected[(category, row["task_id"])] = row

    conditions = []
    failures = []
    cells = []

    def check(name, actual, required):
        conditions.append((name, actual, required, actual == required))

    check("expected units per model", len(expected), 1045)

    masked_cache = {}
    total_records = 0

    for family in ak.MODEL_FAMILIES:
        config = ak.load_config(family)
        evaluation_root = Path(config["output"]["evaluation_dir"])

        seen = Counter()
        primary = {}

        # PRIMARY artifacts only.
        for path in sorted(
            evaluation_root.glob("*/*/offline_screening_result.json")
        ):
            category = path.parent.parent.name
            task_id = path.parent.name
            seen[(category, task_id)] += 1

            try:
                primary[(category, task_id)] = json.loads(path.read_text())
            except Exception as exc:
                failures.append({
                    "model": family, "kind": "unreadable_result",
                    "detail": f"{path}: {type(exc).__name__}",
                })

        check(f"{family}: primary result files", len(seen), 1045)
        check(f"{family}: duplicate composite keys",
              sum(1 for n in seen.values() if n > 1), 0)
        check(f"{family}: missing composite keys",
              sum(1 for k in expected if k not in seen), 0)
        check(f"{family}: unknown composite keys",
              sum(1 for k in seen if k not in expected), 0)

        reproduced = 0
        target_ok = 0
        tests_ok = 0
        per_category = defaultdict(list)

        for key, row in expected.items():
            category, task_id = key
            result = primary.get(key)

            if result is None:
                failures.append({
                    "model": family, "kind": "missing_result",
                    "detail": f"{category}/{task_id}",
                })
                continue

            total_records += 1
            per_category[category].append(result)

            # -- target: recorded path must be the original benchmark file
            recorded_target = result.get("masked_path", "")

            if (recorded_target == row["masked_path"]
                    and recorded_target.endswith("masked.py")
                    and "/ablation_dataset/" not in recorded_target):
                target_ok += 1
            else:
                failures.append({
                    "model": family, "kind": "target_path",
                    "detail": f"{category}/{task_id}",
                })

            # -- positive proof: re-derive the executed program from the
            #    ORIGINAL masked.py plus the stored winning fragment
            fragment_path = result.get("best_fragment_path") or ""
            solution_path = result.get("best_solution_path") or ""

            if fragment_path and solution_path:
                fragment_file = Path(fragment_path)
                solution_file = Path(solution_path)

                if fragment_file.exists() and solution_file.exists():
                    if row["masked_path"] not in masked_cache:
                        masked_cache[row["masked_path"]] = ak.safe_read(
                            row["masked_path"]
                        )

                    masked = masked_cache[row["masked_path"]]
                    fragment = ak.safe_read(fragment_file).rstrip("\n")
                    rederived = extractor.replace_mask_line(masked, fragment)

                    if rederived == ak.safe_read(solution_file):
                        reproduced += 1
                    else:
                        failures.append({
                            "model": family, "kind": "program_not_reproducible",
                            "detail": f"{category}/{task_id}",
                        })
                else:
                    failures.append({
                        "model": family, "kind": "missing_program_artifact",
                        "detail": f"{category}/{task_id}",
                    })
            elif result.get("best_variant") == "no_variant":
                # No code could be extracted; there is no program to reproduce.
                reproduced += 1
            else:
                failures.append({
                    "model": family, "kind": "missing_program_artifact",
                    "detail": f"{category}/{task_id}",
                })

            # -- five test outcomes recorded where the program compiled
            if result.get("syntax_ok"):
                details = []
                for variant in result.get("variant_results", []):
                    if variant.get("variant_name") == result.get("best_variant"):
                        details = variant.get("test_details", [])
                        break

                if len(details) == ak.EXPECTED_TESTS_PER_TASK:
                    tests_ok += 1
                else:
                    failures.append({
                        "model": family, "kind": "test_outcome_count",
                        "detail": f"{category}/{task_id}:{len(details)}",
                    })
            else:
                tests_ok += 1  # syntax failure legitimately runs no test

            # -- recompute pass/fail from the primary record
            recomputed_full = (
                result.get("passed_tests") == result.get("total_tests") == ak.EXPECTED_TESTS_PER_TASK
            )

            if bool(result.get("full_pass")) != recomputed_full:
                failures.append({
                    "model": family, "kind": "full_pass_inconsistent",
                    "detail": f"{category}/{task_id}",
                })

            # -- recompute the failure classification with the frozen function
            expected_reason = (
                "" if recomputed_full else driver.classify_failure(result)
            )

            if (result.get("failure_reason") or "") != expected_reason:
                failures.append({
                    "model": family, "kind": "failure_class_inconsistent",
                    "detail": f"{category}/{task_id}",
                })

        check(f"{family}: target is original masked.py", target_ok, 1045)
        check(f"{family}: program reproducible from original", reproduced, 1045)
        check(f"{family}: test outcomes recorded", tests_ok, 1045)

        # -- per-cell recomputation, then cross-check the wrapper's own files
        for category in categories:
            results = per_category[category]
            distribution = Counter(r.get("passed_tests", 0) for r in results)
            correct = sum(1 for r in results
                          if r.get("passed_tests") == ak.EXPECTED_TESTS_PER_TASK
                          and r.get("total_tests") == ak.EXPECTED_TESTS_PER_TASK)
            modes = Counter(
                driver.classify_failure(r) for r in results
                if not (r.get("passed_tests") == ak.EXPECTED_TESTS_PER_TASK == r.get("total_tests"))
            )

            cell = {
                "model_family": family,
                "model_name": ak.MODEL_TITLES[family],
                "model_identifier": config["model_identifier"],
                "category_number": int(category.split("_")[0]),
                "ablation_variant": category,
                "total": len(results),
                "fully_correct": correct,
                "accuracy": round(correct / len(results), 6) if results else 0,
                "accuracy_percent": round(100.0 * correct / len(results), 4)
                if results else 0,
                "accuracy_drop_pp": round(
                    100.0 - 100.0 * correct / len(results), 4) if results else 0,
                "ablation_error_percent": round(
                    100.0 * (len(results) - correct) / len(results), 4)
                if results else 0,
                "tests_passed_total": sum(r.get("passed_tests", 0)
                                          for r in results),
            }

            for k in range(ak.EXPECTED_TESTS_PER_TASK + 1):
                cell[f"pass_{k}_of_{ak.EXPECTED_TESTS_PER_TASK}"] = distribution.get(k, 0)

            for mode in FAILURE_MODES:
                cell[mode] = modes.get(mode, 0)

            cells.append(cell)

            # distribution must sum to 95
            if sum(distribution.values()) != 95:
                failures.append({
                    "model": family, "kind": "distribution_sum",
                    "detail": f"{category}:{sum(distribution.values())}",
                })

            # correct must equal the full-pass bucket (all EXPECTED_TESTS_PER_TASK inputs)
            if correct != distribution.get(ak.EXPECTED_TESTS_PER_TASK, 0):
                failures.append({
                    "model": family, "kind": "correct_vs_full_pass",
                    "detail": category,
                })

            # Error%, accuracy% and drop must follow the stated formulae.
            #
            # The stored figures are rounded to 4 decimal places, so they are
            # compared against the correctly-rounded exact value. Run 1 of this
            # audit compared the rounded figure against the UNROUNDED exact
            # value with a 1e-9 tolerance and reported 40 spurious failures:
            # only the four cells whose percentage is exact in four decimals
            # (12.5, 62.5) could pass. The check itself is unchanged in intent
            # and still enforces the formula exactly at the stored precision.
            exact_error = 100.0 * (95 - correct) / 95
            exact_accuracy = 100.0 * correct / 95

            if (abs(cell["ablation_error_percent"] - round(exact_error, 4)) > 1e-9
                    or abs(cell["accuracy_percent"]
                           - round(exact_accuracy, 4)) > 1e-9
                    or abs(cell["accuracy_drop_pp"]
                           - round(exact_error, 4)) > 1e-9):
                failures.append({
                    "model": family, "kind": "error_formula",
                    "detail": f"{category}: stored "
                              f"{cell['ablation_error_percent']} vs exact "
                              f"{round(exact_error, 4)}",
                })

            # failure modes must account for every non-correct task
            if sum(modes.values()) != 95 - correct:
                failures.append({
                    "model": family, "kind": "failure_mode_total",
                    "detail": category,
                })

            # cross-check the wrapper's own summary.json
            summary_path = ak.evaluation_dir(config, category) / "summary.json"

            if summary_path.exists():
                summary = json.loads(summary_path.read_text())

                if summary.get("fully_correct") != correct:
                    failures.append({
                        "model": family, "kind": "summary_disagrees",
                        "detail": f"{category}: summary "
                                  f"{summary.get('fully_correct')} vs audit {correct}",
                    })
            else:
                failures.append({
                    "model": family, "kind": "missing_summary",
                    "detail": category,
                })

            # cross-check the wrapper's own results.jsonl
            results_path = ak.evaluation_dir(config, category) / "results.jsonl"

            if results_path.exists():
                long_rows = [json.loads(l) for l in open(results_path)]

                if len(long_rows) != 95:
                    failures.append({
                        "model": family, "kind": "long_row_count",
                        "detail": f"{category}:{len(long_rows)}",
                    })

                if sum(1 for r in long_rows if r["fully_correct"]) != correct:
                    failures.append({
                        "model": family, "kind": "long_rows_disagree",
                        "detail": category,
                    })
            else:
                failures.append({
                    "model": family, "kind": "missing_results_jsonl",
                    "detail": category,
                })

    check("model-category cells", len(cells), 22)
    check("cells with 95 tasks", sum(1 for c in cells if c["total"] == 95), 22)
    check("total task-level records", total_records, 2090)
    check("audit failures", len(failures), 0)

    recompute_path = audits_dir / "independent_recomputation.csv"

    with recompute_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(cells[0]))
        writer.writeheader()
        writer.writerows(sorted(
            cells, key=lambda c: (c["model_family"], c["category_number"])
        ))

    passed = all(c[3] for c in conditions)

    lines = []
    lines.append("=" * 78)
    lines.append("STAGE 18 -- EVALUATION INTEGRITY AUDIT")
    lines.append("=" * 78)
    lines.append(f"experiment    : {ak.EXPERIMENT}")
    lines.append(f"written (UTC) : {datetime.now(timezone.utc).isoformat()}")
    lines.append("")
    lines.append("Every number below is recomputed from the per-task")
    lines.append("offline_screening_result.json files written by the frozen")
    lines.append("evaluator. The wrapper's results.jsonl and summary.json are")
    lines.append("read only to be contradicted, never to be believed.")
    lines.append("")
    lines.append("expected: 4 models x 11 categories x 95 tasks = 2,090 records")
    lines.append("")

    for name, actual, required, ok in conditions:
        lines.append(f"  [{'ok ' if ok else 'FAIL'}] {name:<46} {actual} / {required}")

    lines.append("")
    lines.append("-" * 78)
    lines.append("PER-MODEL TOTALS (recomputed)")
    lines.append("-" * 78)
    lines.append(f"  {'model':<24} {'correct':>8} {'of':>6} {'accuracy':>10} "
                 f"{'error pp':>9}")

    for family in ak.MODEL_FAMILIES:
        rows = [c for c in cells if c["model_family"] == family]
        correct = sum(c["fully_correct"] for c in rows)
        total = sum(c["total"] for c in rows)
        lines.append(
            f"  {ak.MODEL_TITLES[family]:<24} {correct:>8} {total:>6} "
            f"{100.0 * correct / total:>9.2f}% {100.0 - 100.0 * correct / total:>8.2f}"
        )

    lines.append("")
    lines.append("Verified per cell: sum(0/N..N/N) = 95 with N = %d inputs, correct = count(N/N)," % ak.EXPECTED_TESTS_PER_TASK + "")
    lines.append("Error% = 100 x (95 - correct) / 95, and failure modes account")
    lines.append("for every task below N/N.")
    lines.append("")
    lines.append("Evaluation target proven positively: for every unit the executed")
    lines.append("program was re-derived from the ORIGINAL benchmark masked.py plus")
    lines.append("the stored fragment and matched byte for byte.")
    lines.append("")
    lines.append(f"failures recorded: {len(failures)}")

    for failure in failures[:40]:
        lines.append(f"  {failure['model']} {failure['kind']} {failure['detail']}")

    if len(failures) > 40:
        lines.append(f"  ... and {len(failures) - 40} more")

    lines.append("")
    lines.append(f"independent recomputation: {recompute_path}")
    lines.append("")
    lines.append("model calls: 0 | responses regenerated: 0 | tests executed: 0")
    lines.append("")
    lines.append(f"STAGE 18 EVALUATION INTEGRITY: {'PASS' if passed else 'FAIL'}")
    lines.append("=" * 78)

    report = "\n".join(lines) + "\n"
    out_path.write_text(report, encoding="utf-8")

    failures_path = audits_dir / "evaluation_integrity_failures.jsonl"

    with failures_path.open("w", encoding="utf-8") as handle:
        for failure in failures:
            handle.write(json.dumps(failure, ensure_ascii=False) + "\n")

    print(report)
    print("report:", out_path)

    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
