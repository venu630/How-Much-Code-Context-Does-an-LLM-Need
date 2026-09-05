#!/usr/bin/env python3
"""
Offline evaluation for combination subsets.

LINEAGE
  new     : qwen_combination_error_calibration/scripts/evaluate_combination_v1.py
  derived : ablation_dataset/rq1_final56_ablation_execution_v1/scripts/evaluate_final56_ablation_v1.py
  status  : NOT a copy of any scoring logic. common_solved_kit/scripts/evaluate_kit.py
            is IMPORTED and its process_one -- verified byte-identical to the
            final-454 evaluator -- performs every scoring decision: candidate
            construction through the unified extractor, [MASK] substitution,
            ast.parse syntax check, the five test executions at an 8 second
            timeout, the normalised stdout comparison, best-variant selection
            by (passed_tests, syntax_ok, -len(syntax_error)), and failure
            classification. None of it is reimplemented or altered here.

  changes : the unit of work is (subset_id, task_id); raw_dir and out_dir are
            per-subset directories under this experiment.

  unchanged: extractor (58a_extract_unified_final454.py, loaded by
             evaluate_kit.load_extractor), evaluation target semantics,
             timeout, comparator, 5-of-5 pass criterion, failure taxonomy.

EVALUATION TARGET. Rows come from combination_kit_v1.build_run_rows, which sets
row[masked_path] to the ORIGINAL 56-task benchmark masked.py and
row[tests_path] to the ORIGINAL tests.json. evaluate_kit.process_one reads
exactly those two keys, so the executed program is always the original
benchmark program. The combination-ablated file is never opened here.

This module makes no model calls.
"""
import argparse, csv, json, sys, time
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import combination_kit_v1 as ck

driver = ck.load_kit_module("evaluate_kit.py", "kit_evaluate_kit")
FAMILY = "qwen"


def now_iso():
    return datetime.now(timezone.utc).isoformat()


def best_variant_details(result):
    for v in result.get("variant_results", []):
        if v.get("variant_name") == result.get("best_variant"):
            return v.get("test_details", [])
    return []


def read_fragment(result):
    p = result.get("best_fragment_path") or ""
    if not p or not Path(p).exists():
        return ""
    return ck.safe_read(Path(p))


def generation_record(batch, subset_id, task_id):
    mp = ck.generation_dir(batch, subset_id) / task_id / "generation_metadata.json"
    if not mp.exists():
        return {}
    try:
        return json.loads(mp.read_text())
    except Exception:
        return {}


def long_row(config, row, result, gmeta, seconds, from_cache):
    failure = result.get("failure_reason") or ""
    details = best_variant_details(result)
    return {
        "experiment": ck.EXPERIMENT,
        "batch": row["batch"],
        "task_id": result.get("task_id"),
        "problem_id": result.get("problem_id"),
        "node_type": result.get("node_type"),
        "mask_position_bin": result.get("mask_position_bin"),
        "subset_id": row["subset_id"],
        "combination_categories": "+".join("%02d" % c for c in (row.get("combination_categories") or [])),
        "combination_size": row.get("combination_size"),
        "model_name": ck.MODEL_TITLE,
        "model_family": FAMILY,
        "model_identifier": config["model"]["model_identifier"],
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
        "test_1_passed": next((d.get("passed") for d in details if d.get("test_index") == 1), None),
        "test_2_passed": next((d.get("passed") for d in details if d.get("test_index") == 2), None),
        "test_3_passed": next((d.get("passed") for d in details if d.get("test_index") == 3), None),
        "test_4_passed": next((d.get("passed") for d in details if d.get("test_index") == 4), None),
        "test_5_passed": next((d.get("passed") for d in details if d.get("test_index") == 5), None),
        "evaluation_target": row["evaluation_target"],
        "evaluation_target_path": row["masked_path"],
        "tests_path": row["tests_path"],
        "ablated_visible_code_path": row["ablated_visible_code_path"],
        "evaluated_against_ablated_code": False,
        "baseline_token_count": row.get("baseline_token_count"),
        "ablated_token_count": row.get("ablated_token_count"),
        "generation_seconds": gmeta.get("generation_seconds"),
        "generation_status": gmeta.get("status"),
        "evaluation_seconds": round(seconds, 4),
        "evaluated_from_cache": from_cache,
        "extractor": driver.EXTRACTOR_MODULE,
        "run_timeout_seconds": config["evaluation"]["run_timeout_seconds"],
        "config_path": config["_config_path"],
    }


def main():
    p = argparse.ArgumentParser(description="Qwen combination evaluation (%s)" % ck.EXPERIMENT)
    p.add_argument("--batch", required=True, choices=list(ck.BATCHES))
    p.add_argument("--subsets", default="all")
    p.add_argument("--tasks", default=None)
    p.add_argument("--limit-per-subset", type=int, default=None)
    p.add_argument("--force", action="store_true")
    p.add_argument("--run-timeout", type=int, default=None)
    p.add_argument("--out", default=None)
    opts = p.parse_args()

    config = ck.load_config()
    if opts.run_timeout is None:
        opts.run_timeout = config["evaluation"]["run_timeout_seconds"]

    available = ck.available_subsets(opts.batch)
    chosen = available if opts.subsets in (None, "", "all") else \
        [s.strip() for s in opts.subsets.split(",") if s.strip()]
    unknown = [s for s in chosen if s not in available]
    if unknown:
        raise ValueError("unknown subsets: %s" % unknown)

    extractor, extractor_path = driver.load_extractor()
    print("experiment : %s" % ck.EXPERIMENT)
    print("batch      : %s   subsets: %d" % (opts.batch, len(chosen)))
    print("extractor  : %s" % extractor_path)
    print("run timeout: %s s   pass criterion: 5 of 5" % opts.run_timeout)
    print("target     : %s" % ck.EVALUATION_TARGET, flush=True)

    all_rows = []
    for subset_id in chosen:
        rows = ck.build_run_rows(opts.batch, subset_id, verify=True, verify_tests=True)
        if opts.tasks:
            wanted = [t.strip() for t in opts.tasks.split(",") if t.strip()]
            rows = [r for r in rows if r["task_id"] in wanted]
        if opts.limit_per_subset is not None:
            rows = rows[: opts.limit_per_subset]

        raw_dir = ck.generation_dir(opts.batch, subset_id)
        out_dir = ck.evaluation_dir(opts.batch, subset_id)
        out_dir.mkdir(parents=True, exist_ok=True)
        args = argparse.Namespace(force=opts.force, run_timeout=opts.run_timeout)

        correct = 0
        for row in rows:
            tid = row["task_id"]
            rp = out_dir / tid / "offline_screening_result.json"
            cached = rp.exists() and not opts.force
            t0 = time.perf_counter()
            try:
                result = driver.process_one(extractor, row, args, raw_dir, out_dir)
            except Exception as exc:
                result = {"task_id": tid, "problem_id": row.get("problem_id"),
                          "node_type": row.get("node_type"),
                          "mask_position_bin": row.get("mask_position_bin"),
                          "syntax_ok": False,
                          "syntax_error": "offline_evaluator_error:%s:%s" % (type(exc).__name__, exc),
                          "passed_tests": 0, "total_tests": ck.EXPECTED_TESTS_PER_TASK,
                          "full_pass": False, "best_variant": "offline_evaluator_error",
                          "failure_reason": "evaluator_error", "variant_results": []}
            secs = time.perf_counter() - t0
            gmeta = generation_record(opts.batch, subset_id, tid)
            lr = long_row(config, row, result, gmeta, secs, cached)
            all_rows.append(lr)
            if lr["fully_correct"]:
                correct += 1
        print("  %-7s  %2d/%d correct   error %7.4f pp"
              % (subset_id, correct, len(rows), 100.0 * (1 - correct / len(rows))), flush=True)

    out_path = Path(opts.out) if opts.out else \
        ck.batch_root(opts.batch) / ("qwen_%s_evaluation_long_v1.csv" % opts.batch)
    cols = list(all_rows[0].keys())
    with out_path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(all_rows)
    print()
    print("rows written: %d -> %s" % (len(all_rows), out_path))


if __name__ == "__main__":
    main()
