#!/usr/bin/env python3
# PORTED 2026-11-29 for heldout_claude309_v1 (held-out validation, claude: H=214 problems of the own solved set outside the common 95) from <SERVER_ROOT>/empirical_bench_claude309_v1/scripts/evaluate_empirical_v1.py; substitutions in PORT_LOG.json.
# PORTED 2026-11-21 for heldout_claude309_v1 (per-model empirical validation, claude N=309) from <SERVER_ROOT>/ablation_dataset_bench_claude309/rq1_bench_claude309_ablation_execution_v1/scripts/evaluate_bench_claude309_ablation_v1.py; substitutions in PORT_LOG.json.
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/evaluate_bench95_ablation_v1.py by build_model_study_bench.py (execution)
# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/evaluate_final91_ablation_v1.py onto the 309-task bench_claude309 ablation
# by port_exec_bench_claude309.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.
# PORTED 2026-10-28 from rq1_final56_ablation_execution_v1/scripts/evaluate_final56_ablation_v1.py onto the
# 309-task final_dataset ablation by port_exec_scripts_bench_claude309.py; mechanical
# path/count substitutions only, see PORT_LOG.json.
"""
Offline evaluation for rq1_bench_claude309_ablation_execution_v1.

LINEAGE
  new     : rq1_bench_claude309_ablation_execution_v1/scripts/evaluate_bench_claude309_ablation_v1.py
  derived : common_solved_kit/scripts/evaluate_kit.py
  changes :
    1. evaluate_kit is IMPORTED. Its process_one, which was verified
       byte-identical to evaluate_final454_common.process_one in the
       final-454 tree, performs every scoring decision: candidate
       construction through the unified extractor, [MASK] substitution,
       ast.parse syntax check, the five test executions at an 8 second
       timeout, the normalised stdout comparison, best-variant selection by
       (passed_tests, syntax_ok, -len(syntax_error)), and failure
       classification. None of it is reimplemented or altered here.
    2. The unit of work is (category, task_id). raw_dir and out_dir are
       per-category directories under this experiment.
    3. This module additionally emits a long-form record per unit carrying
       the ablation identifiers, the generation timing recovered from the
       frozen generation metadata, and the per-test outcomes. That is
       reporting only; it changes no pass or fail decision.

  unchanged: extractor (58a_extract_unified_final454.py, loaded by
             evaluate_kit.load_extractor), evaluation target semantics,
             timeout, comparator, 5-of-5 pass criterion, failure taxonomy.

EVALUATION TARGET. Rows are built by ablation_kit_v1.build_run_rows, which
sets row['masked_path'] to the ORIGINAL 309-task benchmark masked.py and
row['tests_path'] to the ORIGINAL tests.json. evaluate_kit.process_one reads
exactly those two keys, so the executed program is always the original
benchmark program. visible_code_ablated.py is never opened here. Each output
record states this explicitly so the property is auditable after the fact.

This module makes no model calls.
"""

import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import empirical_kit_v1 as ak

driver = ak.load_kit_module("evaluate_kit.py", "kit_evaluate_kit")


def now_iso():
    return datetime.now(timezone.utc).isoformat()


def best_variant_details(result):
    """Test details of the variant that was selected as best."""
    for variant in result.get("variant_results", []):
        if variant.get("variant_name") == result.get("best_variant"):
            return variant.get("test_details", [])
    return []


def read_fragment(result):
    path = result.get("best_fragment_path") or ""
    if not path:
        return ""
    fragment_path = Path(path)
    if not fragment_path.exists():
        return ""
    return ak.safe_read(fragment_path)


def generation_record(config, category, task_id):
    meta_path = (
        ak.generation_dir(config, category) / task_id / "generation_metadata.json"
    )
    if not meta_path.exists():
        return {}
    try:
        return json.loads(meta_path.read_text())
    except Exception:
        return {}


def long_row(config, family, row, result, generation_meta,
             evaluation_seconds, from_cache):
    failure = result.get("failure_reason") or ""
    details = best_variant_details(result)

    return {
        "experiment": ak.EXPERIMENT,

        "task_id": result.get("task_id"),
        "problem_id": result.get("problem_id"),
        "node_type": result.get("node_type"),
        "parent_node_type": row.get("parent_node_type"),
        "mask_position_bin": result.get("mask_position_bin"),
        "mask_position_bin_original": result.get("mask_position_bin_original"),

        "category_number": row.get("ablation_category_number"),
        "category_name": row.get("ablation_category_removed"),
        "ablation_variant": row.get("ablation_variant"),

        "model_name": ak.MODEL_TITLES[family],
        "model_family": family,
        "model_identifier": config["model_identifier"],

        "prompt_path": row.get("final_prompt_path"),
        "prompt_sha256": row.get("prompt_sha256"),
        "raw_response_path": result.get("raw_completion_path"),

        "extracted_completion": read_fragment(result),
        "winning_extraction_candidate": result.get("best_variant"),
        "extraction_candidates_evaluated": result.get("num_variants"),
        "completed_program_path": result.get("best_solution_path"),

        "tests_passed": result.get("passed_tests"),
        "total_tests": result.get("total_tests"),
        "fully_correct": bool(result.get("full_pass")),

        "syntax_valid": bool(result.get("syntax_ok")),
        "syntax_error": result.get("syntax_error") or "",
        "runtime_error": failure == "runtime_error",
        "timeout": failure == "timeout",
        "output_mismatch": failure == "output_mismatch",
        "generation_failure": failure == "missing_generation",
        "evaluator_error": failure == "evaluator_error",
        "failure_classification": failure,

        "test_outcomes": [
            {
                "test_index": d.get("test_index"),
                "passed": d.get("passed"),
                "error": d.get("error") or "",
            }
            for d in details
        ],

        # Auditable proof of the evaluation target.
        "evaluation_target": row["evaluation_target"],
        "evaluation_target_path": row["masked_path"],
        "tests_path": row["tests_path"],
        "ablated_visible_code_path": row["ablated_visible_code_path"],
        "evaluated_against_ablated_code": False,

        "generation_seconds": generation_meta.get("generation_seconds"),
        "generation_status": generation_meta.get("status"),
        "evaluation_seconds": round(evaluation_seconds, 4),
        "evaluated_from_cache": from_cache,
        "extractor": driver.EXTRACTOR_MODULE,
        "run_timeout_seconds": config["evaluation"]["run_timeout_seconds"],
        "config_path": config["_config_path"],
    }


def evaluate_category(extractor, config, family, category, opts):
    rows = ak.build_run_rows(category, verify=True, verify_tests=True)

    raw_dir = ak.generation_dir(config, category)
    out_dir = ak.evaluation_dir(config, category)
    out_dir.mkdir(parents=True, exist_ok=True)

    if opts.tasks:
        wanted = [t.strip() for t in opts.tasks.split(",") if t.strip()]
        rows = [r for r in rows if r["task_id"] in wanted]

    if opts.limit_per_category is not None:
        rows = rows[: opts.limit_per_category]

    args = argparse.Namespace(force=opts.force, run_timeout=opts.run_timeout)

    long_rows = []

    for i, row in enumerate(rows, 1):
        task_id = row["task_id"]
        result_path = out_dir / task_id / "offline_screening_result.json"
        from_cache = result_path.exists() and not opts.force

        started = time.perf_counter()

        try:
            result = driver.process_one(extractor, row, args, raw_dir, out_dir)
        except Exception as exc:
            result = {
                "task_id": task_id,
                "problem_id": row.get("problem_id"),
                "node_type": row.get("node_type"),
                "mask_position_bin": row.get("mask_position_bin"),
                "mask_position_bin_original": row.get(
                    "mask_position_bin_original"
                ),
                "syntax_ok": False,
                "syntax_error": f"offline_evaluator_error:{type(exc).__name__}:{exc}",
                "passed_tests": 0,
                "total_tests": ak.EXPECTED_TESTS_PER_TASK,
                "full_pass": False,
                "best_variant": "offline_evaluator_error",
                "failure_reason": "evaluator_error",
                "variant_results": [],
            }

        elapsed = time.perf_counter() - started

        record = long_row(
            config, family, row, result,
            generation_record(config, category, task_id),
            elapsed, from_cache,
        )
        long_rows.append(record)

        print(
            f"[done] {category} {i}/{len(rows)} {task_id} "
            f"passed={record['tests_passed']}/5 "
            f"syntax_ok={record['syntax_valid']} "
            f"variant={record['winning_extraction_candidate']}",
            flush=True,
        )

    results_path = out_dir / "results.jsonl"
    with results_path.open("w", encoding="utf-8") as handle:
        for record in long_rows:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")

    correct = sum(1 for r in long_rows if r["fully_correct"])
    total = len(long_rows)

    summary = {
        "experiment": ak.EXPERIMENT,
        "model_family": family,
        "model_identifier": config["model_identifier"],
        "ablation_variant": category,
        "written_at": now_iso(),
        "tasks": total,
        "fully_correct": correct,
        "accuracy": correct / total if total else 0.0,
        "ablation_error_percent": (
            100.0 * (total - correct) / total if total else 0.0
        ),
        "pass_distribution": {
            str(k): sum(1 for r in long_rows if r["tests_passed"] == k)
            for k in range(0, ak.EXPECTED_TESTS_PER_TASK + 1)
        },
        "failure_modes": {
            key: sum(1 for r in long_rows
                     if r["failure_classification"] == key)
            for key in ["syntax_error", "runtime_error", "timeout",
                        "output_mismatch", "missing_generation",
                        "evaluator_error"]
        },
        "extractor": driver.EXTRACTOR_MODULE,
        "evaluation_target": ak.EVALUATION_TARGET,
        "results_path": str(results_path),
    }

    summary_path = out_dir / "summary.json"
    summary_path.write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    return long_rows, summary


def main():
    parser = argparse.ArgumentParser(
        description=f"Offline ablation evaluation ({ak.EXPERIMENT}). "
                    "Makes no model calls."
    )
    parser.add_argument("--model", required=True,
                        choices=ak.MODEL_FAMILIES + ["all"])
    parser.add_argument("--categories", default="all")
    parser.add_argument("--tasks", default=None)
    parser.add_argument("--limit-per-category", type=int, default=None)
    parser.add_argument("--force", action="store_true",
                        help="re-run evaluation for units that already have a "
                             "stored result; never regenerates a response")
    parser.add_argument("--run-timeout", type=int, default=None)
    opts = parser.parse_args()

    families = ak.MODEL_FAMILIES if opts.model == "all" else [opts.model]

    extractor, extractor_path = driver.load_extractor()

    print(f"experiment: {ak.EXPERIMENT}")
    print(f"extractor: {extractor_path}")
    print("model calls: none (offline evaluation)", flush=True)

    for family in families:
        config = ak.load_config(family)

        if opts.run_timeout is None:
            opts.run_timeout = config["evaluation"]["run_timeout_seconds"]

        chosen = ak.resolve_categories(config, opts.categories)

        print()
        print(f"##### {ak.MODEL_TITLES[family]}  "
              f"categories={len(chosen)}  "
              f"run_timeout={opts.run_timeout}s", flush=True)

        for category in chosen:
            _, summary = evaluate_category(
                extractor, config, family, category, opts
            )
            print(
                f"[category] {family} {category} "
                f"correct={summary['fully_correct']}/{summary['tasks']} "
                f"error={summary['ablation_error_percent']:.2f}%",
                flush=True,
            )


if __name__ == "__main__":
    main()
