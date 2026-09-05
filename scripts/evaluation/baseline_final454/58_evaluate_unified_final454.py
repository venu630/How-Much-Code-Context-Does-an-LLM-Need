#!/usr/bin/env python3
"""
Evaluate all four models with the unified extractor.

Writes to offline_outputs_unified/ and offline_reports_unified/ so the
model-specific results produced in Stage 14 are preserved unchanged.
"""
import argparse, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import common_final454 as cf
import evaluate_final454_common as driver

FAMILIES = ["qwen", "claude", "gpt", "glm"]


class Args:
    force = True
    run_timeout = 8


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--families", default=",".join(FAMILIES))
    parser.add_argument("--run-timeout", type=int, default=8)
    opts = parser.parse_args()

    extractor, extractor_path = driver.load_extractor.__wrapped__ \
        if hasattr(driver.load_extractor, "__wrapped__") else (None, None)

    import importlib.util
    path = Path(__file__).resolve().parent / "58a_extract_unified_final454.py"
    spec = importlib.util.spec_from_file_location("extractor_unified", path)
    extractor = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(extractor)

    args = Args()
    args.run_timeout = opts.run_timeout

    rows = cf.read_jsonl(cf.PREPARED_MANIFEST)

    for family in opts.families.split(","):
        config = cf.load_config(family)
        raw_dir = cf.PROJECT_ROOT / config["output"]["raw_generation_dir"]
        out_dir = cf.PROJECT_ROOT / config["output"]["offline_output_dir"].replace(
            "offline_outputs", "offline_outputs_unified")
        report_dir = cf.PROJECT_ROOT / config["output"]["offline_report_dir"].replace(
            "offline_reports", "offline_reports_unified")
        out_dir.mkdir(parents=True, exist_ok=True)
        report_dir.mkdir(parents=True, exist_ok=True)

        print("##### %s  ->  %s" % (family, out_dir), flush=True)

        results = []
        for i, row in enumerate(rows, 1):
            try:
                result = driver.process_one(extractor, row, args, raw_dir, out_dir)
            except Exception as exc:
                result = {
                    "task_id": row["task_id"], "problem_id": row.get("problem_id"),
                    "node_type": row.get("node_type"),
                    "mask_position_bin": row.get("mask_position_bin"),
                    "syntax_ok": False,
                    "syntax_error": "offline_evaluator_error:%s:%s" % (type(exc).__name__, exc),
                    "passed_tests": 0, "total_tests": 5, "full_pass": False,
                    "best_variant": "offline_evaluator_error",
                    "failure_reason": "evaluator_error", "variant_results": [],
                }
            results.append(result)
            if i % 50 == 0:
                print("   %s %d/%d  correct=%d" % (
                    family, i, len(rows), sum(1 for r in results if r["full_pass"])), flush=True)

        driver.write_outputs(results, family, cf.PREPARED_MANIFEST, raw_dir,
                             out_dir, report_dir, path, config)
        correct = sum(1 for r in results if r["full_pass"])
        print("%-8s unified correct=%d/%d rate=%.4f" % (
            family, correct, len(results), correct / len(results)), flush=True)


if __name__ == "__main__":
    main()
