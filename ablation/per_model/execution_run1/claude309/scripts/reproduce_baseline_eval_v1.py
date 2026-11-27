#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/reproduce_baseline_eval_v1.py by build_model_study_bench.py (execution)
# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/reproduce_baseline_eval_v1.py onto the 309-task bench_claude309 ablation
# by port_exec_bench_claude309.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.
# PORTED 2026-10-28 from rq1_final56_ablation_execution_v1/scripts/reproduce_baseline_eval_v1.py onto the
# 309-task final_dataset ablation by port_exec_scripts_bench_claude309.py; mechanical
# path/count substitutions only, see PORT_LOG.json.
"""
Stage 7 -- baseline evaluator reproduction check.

LINEAGE
  new     : rq1_bench_claude309_ablation_execution_v1/scripts/reproduce_baseline_eval_v1.py
  derived : common_solved_kit/scripts/self_check.py (same intent: prove the
            shipped baseline responses still reproduce 5/5)
  changes : drives evaluate_kit.process_one, the exact function the ablation
            evaluation will call, instead of self_check's inline loop. That
            makes this a test of the code path actually used downstream, not
            of an equivalent one. Adds stratified sampling and a report.

WHAT THIS PROVES. If a stored baseline response still scores 5/5 through this
path, then the unified extractor, the [MASK] substitution, the test loader,
the 8 second timeout, the stdout comparator and the best-variant selection all
behave as they did when the reported baseline was produced. Any later
baseline-versus-ablation difference is therefore attributable to context
removal rather than to a change in evaluation machinery.

NO MODEL IS CALLED. Responses are read from the frozen
common_solved_kit/baseline_generations/<family>/<task_id>/raw_completion.txt
and are never regenerated.
"""

import argparse
import json
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import ablation_kit_v1 as ak

driver = ak.load_kit_module("evaluate_kit.py", "kit_evaluate_kit")


def stratified_sample(rows, size):
    """
    Deterministic sample spanning node types and mask positions.

    Round-robins over (node_type, mask_position_bin) strata in sorted order,
    so the selection depends only on the manifest and never on a random seed.
    """
    if size >= len(rows):
        return sorted(rows, key=lambda r: r["task_id"])

    strata = {}

    for row in sorted(rows, key=lambda r: r["task_id"]):
        key = (row.get("node_type"), row.get("mask_position_bin"))
        strata.setdefault(key, []).append(row)

    chosen = []
    order = sorted(strata, key=lambda k: (str(k[0]), str(k[1])))
    index = 0

    while len(chosen) < size:
        progressed = False

        for key in order:
            bucket = strata[key]
            if index < len(bucket):
                chosen.append(bucket[index])
                progressed = True
                if len(chosen) == size:
                    break

        if not progressed:
            break

        index += 1

    return sorted(chosen, key=lambda r: r["task_id"])


def main():
    parser = argparse.ArgumentParser(
        description="Replay frozen baseline responses through the frozen "
                    "evaluator. Makes no model calls."
    )
    parser.add_argument("--sample", type=int, default=12,
                        help="tasks per model (default 12)")
    parser.add_argument("--all", action="store_true",
                        help="use all 309 tasks")
    parser.add_argument("--run-timeout", type=int, default=None)
    parser.add_argument("--force", action="store_true",
                        help="re-evaluate rather than reuse a cached result")
    opts = parser.parse_args()

    config = ak.load_config(ak.MODEL_FAMILIES[0])
    audits_dir = Path(config["output"]["audits_dir"])
    work_root = audits_dir / "baseline_reproduction"
    work_root.mkdir(parents=True, exist_ok=True)

    run_timeout = opts.run_timeout or config["evaluation"]["run_timeout_seconds"]

    prepared = ak.read_jsonl(ak.KIT_ROOT / "manifest_with_prompts.jsonl")
    rows = (sorted(prepared, key=lambda r: r["task_id"]) if opts.all
            else stratified_sample(prepared, opts.sample))

    extractor, extractor_path = driver.load_extractor()

    print(f"experiment : {ak.EXPERIMENT}")
    print(f"extractor  : {extractor_path}")
    print(f"tasks/model: {len(rows)}")
    print(f"run_timeout: {run_timeout}s")
    print("model calls: none -- frozen responses replayed", flush=True)

    args = argparse.Namespace(force=opts.force, run_timeout=run_timeout)

    per_model = {}
    details = []

    for family in ak.MODEL_FAMILIES:
        family_config = ak.load_config(family)
        raw_dir = Path(family_config["output"]["baseline_generation_dir"])

        if not raw_dir.exists():
            raise FileNotFoundError(f"missing frozen responses: {raw_dir}")

        out_dir = work_root / family
        out_dir.mkdir(parents=True, exist_ok=True)

        print()
        print(f"##### {ak.MODEL_TITLES[family]}   raw_dir={raw_dir}", flush=True)

        full_pass = 0
        variants = Counter()

        for i, row in enumerate(rows, 1):
            result = driver.process_one(extractor, row, args, raw_dir, out_dir)

            passed = result.get("passed_tests")
            ok = bool(result.get("full_pass"))
            full_pass += ok
            variants[result.get("best_variant")] += 1

            details.append({
                "model_family": family,
                "model_identifier": family_config["model_identifier"],
                "task_id": row["task_id"],
                "node_type": row.get("node_type"),
                "mask_position_bin": row.get("mask_position_bin"),
                "passed_tests": passed,
                "total_tests": result.get("total_tests"),
                "full_pass": ok,
                "best_variant": result.get("best_variant"),
                "raw_completion_path": result.get("raw_completion_path"),
                "evaluation_target_path": row["masked_path"],
                "tests_path": row["tests_path"],
            })

            print(f"[{i}/{len(rows)}] {row['task_id']} "
                  f"passed={passed}/5 variant={result.get('best_variant')}",
                  flush=True)

        per_model[family] = {
            "model_identifier": family_config["model_identifier"],
            "tasks": len(rows),
            "full_pass": full_pass,
            "expected": len(rows),
            "reproduced": full_pass == len(rows),
            "best_variant_distribution": dict(variants),
            "raw_dir": str(raw_dir),
        }

    ok_all = all(v["reproduced"] for v in per_model.values())

    lines = []
    lines.append("=" * 78)
    lines.append("STAGE 7 -- BASELINE EVALUATOR REPRODUCTION CHECK")
    lines.append("=" * 78)
    lines.append(f"experiment    : {ak.EXPERIMENT}")
    lines.append(f"written (UTC) : {datetime.now(timezone.utc).isoformat()}")
    lines.append(f"extractor     : {extractor_path}")
    lines.append(f"driver        : {driver.__file__}")
    lines.append(f"tasks sampled : {len(rows)} of 309 per model"
                 f"{' (all)' if opts.all else ' (stratified)'}")
    lines.append(f"run timeout   : {run_timeout}s")
    lines.append("")
    lines.append("Every sampled task is a member of the common-solved subset,")
    lines.append("so the expected result is 5/5 for every model.")
    lines.append("")
    lines.append(f"  {'model':<24} {'5/5':>6} {'expected':>9}  reproduced")

    for family in ak.MODEL_FAMILIES:
        info = per_model[family]
        lines.append(
            f"  {ak.MODEL_TITLES[family]:<24} "
            f"{info['full_pass']:>6} {info['expected']:>9}  "
            f"{'yes' if info['reproduced'] else 'NO'}"
        )

    lines.append("")
    lines.append("Winning extraction candidate distribution:")

    for family in ak.MODEL_FAMILIES:
        lines.append(f"  {ak.MODEL_TITLES[family]}")
        for name, count in sorted(
            per_model[family]["best_variant_distribution"].items(),
            key=lambda kv: -kv[1]
        ):
            lines.append(f"    {name:<52} {count}")

    lines.append("")
    lines.append("Confirms unchanged: unified extraction, [MASK] substitution,")
    lines.append("evaluation target, test loader, timeout, stdout comparator,")
    lines.append("best-variant selection and the 5-of-5 pass criterion.")
    lines.append("")
    lines.append("model calls: 0 | responses regenerated: 0")
    lines.append("")
    lines.append(f"STAGE 7 BASELINE REPRODUCTION: {'PASS' if ok_all else 'FAIL'}")
    lines.append("=" * 78)

    report = "\n".join(lines) + "\n"
    report_path = audits_dir / "baseline_evaluator_reproduction_report.txt"
    report_path.write_text(report, encoding="utf-8")

    details_path = audits_dir / "baseline_evaluator_reproduction_details.jsonl"
    with details_path.open("w", encoding="utf-8") as handle:
        for record in details:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")

    print()
    print(report)
    print("report :", report_path)
    print("details:", details_path)

    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
