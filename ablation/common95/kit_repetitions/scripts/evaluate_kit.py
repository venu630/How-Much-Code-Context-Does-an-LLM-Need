"""
Offline saved-completion evaluation driver for the final-454 baseline.

Derived from the four final-198 evaluators, which were structurally identical
and differed only in their output paths and in which model-specific extractor
they loaded:

  old_dataset_198/scripts/31c_evaluate_qwen_final198_saved.py
  old_dataset_198/scripts/32c_evaluate_gpt54mini_final198_saved.py
  old_dataset_198/scripts/33c_evaluate_claude46_final198_saved.py
  old_dataset_198/scripts/34c_evaluate_glm45air_final198_saved.py

Those four files were copies of one another. Here the shared driver is written
once and the four thin per-model entry points supply the model family. The
model-specific part, the extractor module, is still loaded through importlib
exactly as before, so Qwen keeps its four-variant extractor and Claude keeps
its prose-scoring extractor.

Extraction is unified across all four models (see EXTRACTOR_MODULE below).
All other evaluation semantics are unchanged from final-198:

  the [MASK] line is replaced by the fragment
  the complete program is syntax checked with ast.parse
  each of the five tests runs with an 8 second timeout
  stdout is compared after normalisation, and a non-zero exit code fails
  the reported result is the best variant by (passed_tests, syntax_ok)
  a task counts as correct only at 5 of 5

Two changes, both forced or additive:

  1. Tests are read through common_final454.load_tests, which renames the
     final-454 'stdin' key to the 'input' key that evaluate_variant reads.
     Without this every test would run on empty stdin.
  2. The report additionally breaks results down by node type and mask
     position and counts failure modes. This is reporting only and does not
     affect any pass or fail decision.
"""

import argparse
import csv
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import common_kit as cf

# Extraction procedure.
#
# ONE unified extractor is used for all four models. There is no per-model
# extraction path: the earlier per-model extractors differed in both the base
# extractor and the reindentation transform set, which made extraction a
# confound in the model comparison. A model could score lower because of the
# text-parsing heuristic attached to it rather than because of the code it
# generated; Claude Sonnet 4.6 lost 13 tasks that way.
#
# The unified extractor is the union of all four original candidate sets.
# Because the union is a superset of every original set and the score is a
# maximum over candidates, no task can score lower under it.
#
# 58a_extract_unified_final454.py reimplements nothing: it imports the verbatim
# functions from 52a (first-fence base and all transforms) and 53a (longest
# fence with prose-block scoring base), which were themselves copied verbatim
# from the frozen final-198 screening scripts. Those two modules are therefore
# load-bearing and must not be removed. 51a and 54a are retained only as the
# verbatim provenance record of the superseded per-model extractors and are no
# longer executed.
EXTRACTOR_MODULE = "58a_extract_unified_final454.py"

MODEL_TITLES = {
    "qwen": "Qwen3-Coder-Next Q8_0",
    "gpt": "GPT-5.4-mini",
    "claude": "Claude Sonnet 4.6",
    "glm": "GLM-4.5-Air Q5_K_M",
}


def load_extractor(model_family=None):
    """Load the unified extractor. The argument is accepted and ignored so the
    four per-model entry points keep a uniform call signature."""
    module_path = Path(__file__).resolve().parent / EXTRACTOR_MODULE

    if not module_path.exists():
        raise FileNotFoundError(
            f"Missing extractor module {module_path}."
        )

    spec = importlib.util.spec_from_file_location("extractor_unified", module_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module, module_path


def classify_failure(result):
    """Assign one primary failure reason to a task that did not pass 5 of 5."""
    if result.get("best_variant") == "missing_raw_completion":
        return "missing_generation"

    if result.get("best_variant") == "offline_evaluator_error":
        return "evaluator_error"

    if not result.get("syntax_ok"):
        return "syntax_error"

    details = []
    for variant in result.get("variant_results", []):
        if variant.get("variant_name") == result.get("best_variant"):
            details = variant.get("test_details", [])
            break

    errors = [d.get("error") or "" for d in details]

    if any(error == "timeout" for error in errors):
        return "timeout"

    if any(error.startswith("nonzero_return") for error in errors):
        return "runtime_error"

    if any(error.startswith("run_error") for error in errors):
        return "runtime_error"

    return "output_mismatch"


def process_one(extractor, row, args, raw_dir, out_dir):
    task_id = row["task_id"]

    task_out_dir = out_dir / task_id
    task_out_dir.mkdir(parents=True, exist_ok=True)

    result_path = task_out_dir / "offline_screening_result.json"

    if result_path.exists() and not args.force:
        return json.loads(result_path.read_text())

    raw_path = raw_dir / task_id / "raw_completion.txt"

    base_fields = {
        "task_id": task_id,
        "problem_id": row.get("problem_id"),
        "node_type": row.get("node_type"),
        "mask_position_bin": row.get("mask_position_bin"),
        "mask_position_bin_original": row.get("mask_position_bin_original"),
        "parent_node_type": row.get("parent_node_type"),
    }

    if not raw_path.exists():
        result = {
            **base_fields,
            "syntax_ok": False,
            "syntax_error": f"missing_raw_completion:{raw_path}",
            "passed_tests": 0,
            "total_tests": cf.EXPECTED_TESTS_PER_TASK,
            "full_pass": False,
            "best_variant": "missing_raw_completion",
            "raw_completion_path": str(raw_path),
            "variant_results": [],
        }
        result_path.write_text(
            json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        return result

    prompt_path = Path(row["final_prompt_path"])
    masked_path = Path(row["masked_path"])
    tests_path = Path(row["tests_path"])

    raw_completion = extractor.safe_read(raw_path)
    masked_code = extractor.safe_read(masked_path)
    tests = cf.load_tests(tests_path)

    if len(tests) != cf.EXPECTED_TESTS_PER_TASK:
        raise RuntimeError(
            f"{task_id}: expected {cf.EXPECTED_TESTS_PER_TASK} tests, "
            f"found {len(tests)}"
        )

    variants = extractor.make_variants(raw_completion, masked_code)

    variant_results = []

    for variant_name, fragment in variants:
        completed_code = extractor.replace_mask_line(masked_code, fragment)

        solution_path = task_out_dir / f"solution_{variant_name}.py"
        fragment_path = task_out_dir / f"fragment_{variant_name}.pyfrag"

        solution_path.write_text(completed_code, encoding="utf-8")
        fragment_path.write_text(fragment + "\n", encoding="utf-8")

        syntax_ok, syntax_error = extractor.syntax_check(completed_code)

        if syntax_ok:
            passed_tests, test_details = extractor.evaluate_variant(
                solution_path=solution_path,
                tests=tests,
                timeout_seconds=args.run_timeout,
            )
        else:
            passed_tests = 0
            test_details = []

        variant_results.append(
            {
                "variant_name": variant_name,
                "syntax_ok": syntax_ok,
                "syntax_error": syntax_error,
                "passed_tests": passed_tests,
                "total_tests": len(tests),
                "solution_path": str(solution_path),
                "fragment_path": str(fragment_path),
                "test_details": test_details,
            }
        )
        if syntax_ok and passed_tests == len(tests):
            break  # per-model study: first full-pass candidate is the winner under the stable max rule

    if not variant_results:
        best = {
            "variant_name": "no_variant",
            "syntax_ok": False,
            "syntax_error": "no usable code extracted",
            "passed_tests": 0,
            "total_tests": len(tests),
            "solution_path": "",
            "fragment_path": "",
            "test_details": [],
        }
        variant_results = [best]
    else:
        best = sorted(
            variant_results,
            key=lambda x: (
                x["passed_tests"],
                1 if x["syntax_ok"] else 0,
                -len(x.get("syntax_error", "")),
            ),
            reverse=True,
        )[0]

    result = {
        **base_fields,
        "prompt_path": str(prompt_path),
        "masked_path": str(masked_path),
        "tests_path": str(tests_path),
        "raw_completion_path": str(raw_path),
        "num_variants": len(variant_results),
        "best_variant": best["variant_name"],
        "syntax_ok": best["syntax_ok"],
        "syntax_error": best["syntax_error"],
        "passed_tests": best["passed_tests"],
        "total_tests": best["total_tests"],
        "full_pass": best["passed_tests"] == best["total_tests"],
        "best_solution_path": best.get("solution_path", ""),
        "best_fragment_path": best.get("fragment_path", ""),
        "variant_results": variant_results,
    }

    result["failure_reason"] = (
        "" if result["full_pass"] else classify_failure(result)
    )

    result_path.write_text(
        json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return result


def write_outputs(results, model_family, manifest_path, raw_dir,
                  out_dir, report_dir, extractor_path, config):
    out_dir.mkdir(parents=True, exist_ok=True)
    report_dir.mkdir(parents=True, exist_ok=True)

    prefix = model_family

    out_results = out_dir / f"{prefix}_offline_screening_results.jsonl"
    out_summary_csv = out_dir / f"{prefix}_offline_screening_summary.csv"
    out_report = report_dir / f"{prefix}_offline_screening_report.txt"
    out_inspect = report_dir / f"inspect_{prefix}_offline_screening.txt"

    with out_results.open("w", encoding="utf-8") as file:
        for result in results:
            file.write(json.dumps(result, ensure_ascii=False) + "\n")

    fieldnames = [
        "task_id",
        "problem_id",
        "node_type",
        "mask_position_bin",
        "best_variant",
        "syntax_ok",
        "passed_tests",
        "total_tests",
        "full_pass",
        "failure_reason",
        "syntax_error",
        "best_solution_path",
        "raw_completion_path",
    ]

    with out_summary_csv.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for result in results:
            writer.writerow({k: result.get(k, "") for k in fieldnames})

    total = len(results)
    full_pass = sum(1 for r in results if r.get("full_pass"))
    syntax_ok = sum(1 for r in results if r.get("syntax_ok"))
    syntax_bad = total - syntax_ok

    pass_dist = Counter(r.get("passed_tests", 0) for r in results)
    node_dist = Counter(r.get("node_type", "UNKNOWN") for r in results)
    variant_dist = Counter(r.get("best_variant", "UNKNOWN") for r in results)
    failure_dist = Counter(
        r.get("failure_reason") for r in results if not r.get("full_pass")
    )

    node_pass = Counter(
        r.get("node_type") for r in results if r.get("full_pass")
    )
    position_dist = Counter(r.get("mask_position_bin", "UNKNOWN") for r in results)
    position_pass = Counter(
        r.get("mask_position_bin") for r in results if r.get("full_pass")
    )

    lines = []
    lines.append(
        f"{MODEL_TITLES[model_family]} offline saved-completion screening "
        "report (final-454)"
    )
    lines.append("=" * 80)
    lines.append(f"config: {config['_config_path']}")
    lines.append(f"extractor: {extractor_path}")
    lines.append(f"manifest: {manifest_path}")
    lines.append(f"raw_dir: {raw_dir}")
    lines.append(f"processed_tasks: {total}")
    lines.append("")
    lines.append(f"syntax_ok: {syntax_ok}")
    lines.append(f"syntax_bad: {syntax_bad}")
    lines.append("")
    lines.append(f"full_pass_5_of_5: {full_pass}")
    lines.append(
        f"full_pass_rate: {full_pass / total if total else 0:.4f}"
    )
    lines.append("")
    lines.append("Passed test count distribution:")
    for k in range(0, cf.EXPECTED_TESTS_PER_TASK + 1):
        lines.append(f"{k}/5: {pass_dist.get(k, 0)}")
    lines.append("")
    lines.append("Mask node type distribution:")
    for key, value in node_dist.most_common():
        lines.append(f"{key}: {value}")
    lines.append("")
    lines.append("Accuracy by node type:")
    for key in sorted(node_dist):
        passed = node_pass.get(key, 0)
        count = node_dist[key]
        lines.append(
            f"{key}: {passed}/{count} = {passed / count if count else 0:.4f}"
        )
    lines.append("")
    lines.append("Accuracy by mask position:")
    for key in sorted(position_dist):
        passed = position_pass.get(key, 0)
        count = position_dist[key]
        lines.append(
            f"{key}: {passed}/{count} = {passed / count if count else 0:.4f}"
        )
    lines.append("")
    lines.append("Failure reasons among tasks below 5/5:")
    for key, value in failure_dist.most_common():
        lines.append(f"{key}: {value}")
    lines.append("")
    lines.append("Best variant distribution:")
    for key, value in variant_dist.most_common():
        lines.append(f"{key}: {value}")
    lines.append("")
    lines.append("Outputs:")
    lines.append(str(out_results))
    lines.append(str(out_summary_csv))
    lines.append(str(out_report))

    out_report.write_text("\n".join(lines) + "\n", encoding="utf-8")

    inspect_lines = []
    for result in results:
        if not result.get("full_pass"):
            inspect_lines.append(
                f"{result['task_id']} passed={result.get('passed_tests')}/5 "
                f"syntax_ok={result.get('syntax_ok')} "
                f"reason={result.get('failure_reason')} "
                f"variant={result.get('best_variant')} "
                f"solution={result.get('best_solution_path')}"
            )

    out_inspect.write_text("\n".join(inspect_lines) + "\n", encoding="utf-8")

    return out_results, out_summary_csv, out_report


def run(model_family):
    config = cf.load_config(model_family)

    raw_dir = cf.PROJECT_ROOT / config["output"]["raw_generation_dir"]
    out_dir = cf.PROJECT_ROOT / config["output"]["offline_output_dir"]
    report_dir = cf.PROJECT_ROOT / config["output"]["offline_report_dir"]

    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", default=str(cf.PREPARED_MANIFEST))
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--run-timeout", type=int,
                        default=config["evaluation"]["run_timeout_seconds"])
    parser.add_argument("--raw-dir", default=None,
                        help="directory of raw completions to evaluate; "
                             "defaults to this kit's generation output. Pass "
                             "baseline_generations/<model> to replay the "
                             "shipped baseline.")
    parser.add_argument("--out-suffix", default="",
                        help="suffix appended to the output directories, so a "
                             "replay does not overwrite a live run")
    args = parser.parse_args()

    if args.raw_dir:
        raw_dir = Path(args.raw_dir)
        if not raw_dir.is_absolute():
            raw_dir = cf.KIT_ROOT / raw_dir
    if args.out_suffix:
        out_dir = out_dir.parent / (out_dir.name + args.out_suffix)
        report_dir = report_dir.parent / (report_dir.name + args.out_suffix)

    extractor, extractor_path = load_extractor()

    manifest_path = Path(args.manifest)
    rows = cf.read_jsonl(manifest_path)

    if not args.all:
        if args.limit is None:
            args.limit = 3
        rows = rows[: args.limit]
    elif args.limit is not None:
        rows = rows[: args.limit]

    out_dir.mkdir(parents=True, exist_ok=True)
    report_dir.mkdir(parents=True, exist_ok=True)

    print(f"config: {config['_config_path']}")
    print(f"extractor: {extractor_path.name}")
    print(f"raw_dir: {raw_dir}")
    print(f"run_timeout: {args.run_timeout}s", flush=True)

    results = []

    for i, row in enumerate(rows, 1):
        task_id = row["task_id"]
        print(f"[progress] {i}/{len(rows)} {task_id}", flush=True)

        try:
            result = process_one(extractor, row, args, raw_dir, out_dir)
        except Exception as exc:
            result = {
                "task_id": task_id,
                "problem_id": row.get("problem_id"),
                "node_type": row.get("node_type"),
                "mask_position_bin": row.get("mask_position_bin"),
                "syntax_ok": False,
                "syntax_error": (
                    f"offline_evaluator_error:{type(exc).__name__}:{exc}"
                ),
                "passed_tests": 0,
                "total_tests": cf.EXPECTED_TESTS_PER_TASK,
                "full_pass": False,
                "best_variant": "offline_evaluator_error",
                "failure_reason": "evaluator_error",
                "variant_results": [],
            }

        results.append(result)

        print(
            f"[done] {i}/{len(rows)} {task_id} "
            f"passed={result.get('passed_tests')}/5 "
            f"syntax_ok={result.get('syntax_ok')} "
            f"variant={result.get('best_variant')}",
            flush=True,
        )

    out_results, out_summary_csv, out_report = write_outputs(
        results,
        model_family,
        manifest_path,
        raw_dir,
        out_dir,
        report_dir,
        extractor_path,
        config,
    )

    full_pass = sum(1 for r in results if r.get("full_pass"))
    print("processed_tasks:", len(results))
    print("full_pass_5_of_5:", full_pass)
    print("full_pass_rate:", full_pass / len(results) if results else 0)
    print("results:", out_results)
    print("summary_csv:", out_summary_csv)
    print("report:", out_report)
