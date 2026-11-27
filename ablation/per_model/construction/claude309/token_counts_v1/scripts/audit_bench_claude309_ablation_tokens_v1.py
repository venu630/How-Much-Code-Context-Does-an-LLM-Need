#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/token_counts_v1/scripts/audit_bench95_ablation_tokens_v1.py by build_model_study_bench.py (token counts)
# PORTED 2026-11-14 from ablation_dataset_final91/token_counts_v1/scripts/audit_final91_ablation_tokens_v1.py onto the 309-task bench_claude309 ablation by port_tokens_bench_claude309.py; mechanical substitutions only.
# PORTED 2026-10-28 from ablation_dataset/token_counts_v1/scripts/audit_final56_ablation_tokens_v1.py onto the
# 309-task final_dataset ablation by port_token_scripts_bench_claude309.py; see PORT_LOG.json.
"""
Stage 13 -- independent recalculation audit of the ablation token counts.

Reloads the result files and trusts nothing produced by the counting or
summarising scripts.  Every derived quantity is recomputed from the raw token
counts, every digest is re-verified against the bytes on disk, and every
category total is rebuilt from the long form and compared with the summary CSV.

Checks
  A  completeness   13,596 keys present, unique, all four models, all 11 categories
  B  arithmetic     tokens_removed and token_reduction_percent recomputed
  C  category sums  44 model-category totals rebuilt and compared
  D  baseline       every pairing matches the validated 1236 counts
  E  digests        3399 ablated + 309 baseline files re-hashed from disk
  F  provenance     every ablated path lies inside the PASS ablation dataset
  G  code-only      the measured file is visible_code_ablated.py and carries no
                    prompt wrapper, instruction text or markdown fence

No model, benchmark program, test or evaluator is executed.
"""

import csv
import hashlib
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

ABLATION = Path("<SERVER_ROOT>/ablation_dataset_bench_claude309")
KIT = Path("<SERVER_ROOT>/solved_kit_bench_claude309")
OUT = ABLATION / "token_counts_v1"

LONG = OUT / "results" / "ablation_token_counts_long.jsonl"
WIDE = OUT / "results" / "ablation_token_counts_wide.csv"
SUMMARY = OUT / "results" / "category_token_summary.csv"
BASELINE = KIT / "results" / "token_counts_checkpoint.jsonl"

MODELS = ["qwen", "gpt", "claude", "glm"]
EXPECTED_ROWS = 13596
EXPECTED_VARIANTS = 3399
EXPECTED_TASKS = 309
EXPECTED_CATEGORIES = 11
TOLERANCE = 1e-9

# Text that must never appear in a counted file: it would mean prompt scaffolding
# was measured instead of code.
PROMPT_MARKERS = [
    "Complete the missing code in the Python program.",
    "Problem title:", "Problem description:", "Input format:", "Output format:",
    "Return only the Python code", "```python", "```",
]


def write_verified(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    if path.read_bytes() != data:
        raise IOError(f"verified write failed for {path}")


def main():
    failures = defaultdict(list)

    def fail(check, detail):
        failures[check].append(str(detail)[:300])

    rows = [json.loads(l) for l in LONG.read_text().splitlines() if l.strip()]
    baseline = {}
    for line in BASELINE.read_text().splitlines():
        if line.strip():
            row = json.loads(line)
            baseline[row["program_id"]] = row

    # ---- A completeness -----------------------------------------------------
    keys = [(r["task_id"], r["ablation_variant"], r["model_family"]) for r in rows]
    unique = set(keys)
    if len(rows) != EXPECTED_ROWS:
        fail("completeness", f"{len(rows)} rows, expected {EXPECTED_ROWS}")
    if len(unique) != EXPECTED_ROWS:
        fail("completeness", f"{len(unique)} unique keys, expected {EXPECTED_ROWS}")
    duplicates = len(keys) - len(unique)

    tasks = {r["task_id"] for r in rows}
    variants = {r["ablation_variant"] for r in rows}
    models = {r["model_family"] for r in rows}
    if len(tasks) != EXPECTED_TASKS:
        fail("completeness", f"{len(tasks)} tasks")
    if len(variants) != EXPECTED_CATEGORIES:
        fail("completeness", f"{len(variants)} categories")
    if models != set(MODELS):
        fail("completeness", f"models {sorted(models)}")

    for task in tasks:
        for variant in variants:
            for model in MODELS:
                if (task, variant, model) not in unique:
                    fail("completeness", f"missing {task}/{variant}/{model}")

    # ---- B arithmetic -------------------------------------------------------
    arithmetic_mismatch = 0
    for row in rows:
        b, a = row["baseline_token_count"], row["ablated_token_count"]
        if b <= 0 or a <= 0:
            fail("arithmetic", f"{row['task_id']}: non-positive count")
        if row["tokens_removed"] != b - a:
            arithmetic_mismatch += 1
            fail("arithmetic", f"{row['task_id']}/{row['ablation_variant']}/"
                               f"{row['model_family']}: removed")
        if abs(row["token_reduction_percent"] - 100.0 * (b - a) / b) > TOLERANCE:
            arithmetic_mismatch += 1
            fail("arithmetic", f"{row['task_id']}/{row['ablation_variant']}/"
                               f"{row['model_family']}: percent")
        if row["negative_token_reduction"] != (b - a < 0):
            fail("arithmetic", f"{row['task_id']}: negative flag")

    negatives = [r for r in rows if r["baseline_token_count"] < r["ablated_token_count"]]

    # ---- C category sums ----------------------------------------------------
    rebuilt = defaultdict(lambda: [0, 0])
    for row in rows:
        key = (row["category_number"], row["model_family"])
        rebuilt[key][0] += row["baseline_token_count"]
        rebuilt[key][1] += row["ablated_token_count"]

    summary_rows = list(csv.DictReader(SUMMARY.read_text().splitlines()))
    if len(summary_rows) != 44:
        fail("category_sums", f"{len(summary_rows)} summary rows, expected 44")
    for entry in summary_rows:
        key = (int(entry["category_number"]), entry["model_family"])
        base_sum, abl_sum = rebuilt[key]
        if int(entry["sum_baseline_tokens"]) != base_sum:
            fail("category_sums", f"{key}: baseline {entry['sum_baseline_tokens']} vs {base_sum}")
        if int(entry["sum_ablated_tokens"]) != abl_sum:
            fail("category_sums", f"{key}: ablated {entry['sum_ablated_tokens']} vs {abl_sum}")
        if int(entry["total_tokens_removed"]) != base_sum - abl_sum:
            fail("category_sums", f"{key}: removed")
        expected_pct = 100.0 * (base_sum - abl_sum) / base_sum
        if abs(float(entry["aggregate_reduction_percent"]) - expected_pct) > 1e-6:
            fail("category_sums", f"{key}: aggregate percent")
        if int(entry["tasks"]) != EXPECTED_TASKS:
            fail("category_sums", f"{key}: {entry['tasks']} tasks")

    # ---- D baseline pairing -------------------------------------------------
    for row in rows:
        base_row = baseline.get(row["task_id"])
        if base_row is None:
            fail("baseline", f"{row['task_id']}: no baseline row")
            continue
        if base_row[f"{row['model_family']}_tokens"] != row["baseline_token_count"]:
            fail("baseline", f"{row['task_id']}/{row['model_family']}: value differs")
        if base_row["code_sha256"] != row["baseline_sha256"]:
            fail("baseline", f"{row['task_id']}: baseline digest differs")

    # ---- E digests ----------------------------------------------------------
    digest_cache = {}
    for row in rows:
        for path_key, sha_key in [("ablated_code_path", "ablated_sha256"),
                                  ("baseline_code_path", "baseline_sha256")]:
            path = row[path_key]
            if path not in digest_cache:
                digest_cache[path] = hashlib.sha256(
                    Path(path).read_bytes()).hexdigest()
            if digest_cache[path] != row[sha_key]:
                fail("digests", f"{path}")

    # ---- F provenance -------------------------------------------------------
    dataset_root = (ABLATION / "datasets").resolve()
    for row in rows:
        resolved = Path(row["ablated_code_path"]).resolve()
        try:
            resolved.relative_to(dataset_root)
        except ValueError:
            fail("provenance", f"outside the PASS dataset: {resolved}")
        if resolved.name != "visible_code_ablated.py":
            fail("provenance", f"unexpected filename: {resolved.name}")

    # ---- G code-only --------------------------------------------------------
    checked = set()
    for row in rows:
        path = row["ablated_code_path"]
        if path in checked:
            continue
        checked.add(path)
        text = Path(path).read_text(encoding="utf-8")
        for marker in PROMPT_MARKERS:
            if marker in text:
                fail("code_only", f"{path}: contains {marker!r}")
        if text.count("[MASK]") != 1:
            fail("code_only", f"{path}: [MASK] count {text.count('[MASK]')}")

    # ---- wide table cross-check ---------------------------------------------
    wide_rows = list(csv.DictReader(WIDE.read_text().splitlines()))
    if len(wide_rows) != EXPECTED_VARIANTS:
        fail("wide", f"{len(wide_rows)} rows, expected {EXPECTED_VARIANTS}")
    by_key = {(r["task_id"], r["ablation_variant"], r["model_family"]): r for r in rows}
    for entry in wide_rows:
        for model in MODELS:
            source = by_key.get((entry["task_id"], entry["category"], model))
            if source is None:
                fail("wide", f"{entry['task_id']}/{entry['category']}/{model} missing")
                continue
            if int(entry[f"{model}_ablated_tokens"]) != source["ablated_token_count"]:
                fail("wide", f"{entry['task_id']}/{model}: ablated differs")
            if int(entry[f"{model}_tokens_removed"]) != source["tokens_removed"]:
                fail("wide", f"{entry['task_id']}/{model}: removed differs")

    total_failures = sum(len(v) for v in failures.values())
    lines = ["=" * 78,
             "STAGE 13 -- INDEPENDENT RECALCULATION AUDIT",
             "=" * 78,
             f"long rows loaded                = {len(rows)}",
             f"unique (task,category,model)    = {len(unique)} / {EXPECTED_ROWS}",
             f"duplicate measurements          = {duplicates}",
             f"missing measurements            = {EXPECTED_ROWS - len(unique)}",
             f"tasks / categories / models     = {len(tasks)} / {len(variants)} / {len(models)}",
             f"calculation mismatches          = {arithmetic_mismatch}",
             f"negative token reductions       = {len(negatives)}",
             f"category summary rows           = {len(summary_rows)} / 44",
             f"wide rows                       = {len(wide_rows)} / {EXPECTED_VARIANTS}",
             f"distinct files re-hashed        = {len(digest_cache)}",
             f"ablated files checked code-only = {len(checked)}",
             ""]
    for check in ["completeness", "arithmetic", "category_sums", "baseline",
                  "digests", "provenance", "code_only", "wide"]:
        lines.append(f"  {check:<16} failures = {len(failures.get(check, []))}")
        for item in failures.get(check, [])[:5]:
            lines.append(f"      {item}")
    lines += ["",
              f"total failures = {total_failures}",
              "model generations executed = false | benchmark programs executed = false",
              "tests executed = false | evaluators executed = false",
              f"STAGE 13 RESULT: {'PASS' if total_failures == 0 else 'FAIL'}",
              "=" * 78]

    report = "\n".join(lines) + "\n"
    write_verified(OUT / "audits" / "independent_recalculation_report.txt", report)
    print(report)
    return 0 if total_failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
