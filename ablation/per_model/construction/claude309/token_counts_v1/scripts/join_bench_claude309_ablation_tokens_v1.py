#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/token_counts_v1/scripts/join_bench95_ablation_tokens_v1.py by build_model_study_bench.py (token counts)
# PORTED 2026-11-14 from ablation_dataset_final91/token_counts_v1/scripts/join_final91_ablation_tokens_v1.py onto the 309-task bench_claude309 ablation by port_tokens_bench_claude309.py; mechanical substitutions only.
# PORTED 2026-10-28 from ablation_dataset/token_counts_v1/scripts/join_final56_ablation_tokens_v1.py onto the
# 309-task final_dataset ablation by port_token_scripts_bench_claude309.py; see PORT_LOG.json.
"""
Stage 11 -- join every ablated measurement to its baseline and compute reductions.

Reads the measurement checkpoint and the validated 1236 baseline counts, pairs on
(task_id, model), and emits the long and wide result sets.

Baseline B(t,m) is the count for masked.py exactly as stored, per the principal
investigator's ruling: masked.py is the original code carrying the mask.

Arithmetic is done at full float precision; rounding happens only at
presentation.  No model, benchmark program, test or evaluator is executed.
"""

import csv
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

ABLATION = Path("<SERVER_ROOT>/ablation_dataset_bench_claude309")
KIT = Path("<SERVER_ROOT>/solved_kit_bench_claude309")
OUT = ABLATION / "token_counts_v1"

CHECKPOINT = OUT / "logs" / "ablation_token_counts_checkpoint.jsonl"
BASELINE = KIT / "results" / "token_counts_checkpoint.jsonl"
RESULTS = OUT / "results"
AUDITS = OUT / "audits"

MODELS = [
    ("qwen", "Qwen3-Coder-Next Q8_0"),
    ("gpt", "GPT-5.4-mini"),
    ("claude", "Claude Sonnet 4.6"),
    ("glm", "GLM-4.5-Air Q5_K_M"),
]
EXPECTED = 13596


def write_verified(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    if path.read_bytes() != data:
        raise IOError(f"verified write failed for {path}")
    return len(data)


def main():
    baseline = {}
    for line in BASELINE.read_text().splitlines():
        if line.strip():
            row = json.loads(line)
            baseline[row["program_id"]] = row

    latest = {}
    for line in CHECKPOINT.read_text().splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        if not row.get("count_success"):
            continue
        latest[(row["task_id"], row["ablation_variant"], row["model_family"])] = row

    problems = []
    long_rows = []
    for (task_id, variant, model), row in sorted(latest.items()):
        base_row = baseline.get(task_id)
        if base_row is None:
            problems.append(f"{task_id}/{variant}/{model}: no baseline row")
            continue
        b = base_row[f"{model}_tokens"]
        a = row["ablated_token_count"]
        if not isinstance(b, int) or b <= 0:
            problems.append(f"{task_id}/{model}: non-positive baseline {b!r}")
            continue

        removed = b - a
        percent = 100.0 * removed / b
        long_rows.append({
            "task_id": task_id,
            "problem_id": row["problem_id"],
            "category_number": row["category_number"],
            "category_name": row["category_name"],
            "ablation_variant": variant,

            "baseline_code_path": str(KIT / "dataset" / "tasks" / task_id / "masked.py"),
            "ablated_code_path": row["ablated_code_path"],
            "baseline_sha256": base_row["code_sha256"],
            "ablated_sha256": row["ablated_sha256"],
            "baseline_character_count": base_row["code_characters"],
            "ablated_character_count": row["ablated_character_count"],
            "baseline_line_count": base_row["code_lines"],
            "ablated_line_count": row["ablated_line_count"],

            "model_family": model,
            "model_identifier": row["model_identifier"],
            "tokenizer_or_counting_mechanism": row["tokenizer_or_counting_mechanism"],
            "tokenizer_revision": row["tokenizer_revision"],
            "library_or_api_version": row["library_or_api_version"],

            "baseline_token_count": b,
            "ablated_token_count": a,
            "tokens_removed": removed,
            "token_reduction_percent": percent,
            "negative_token_reduction": removed < 0,

            "count_success": True,
            "count_error": None,
        })

    keys = {(r["task_id"], r["ablation_variant"], r["model_family"]) for r in long_rows}
    duplicates = len(long_rows) - len(keys)
    negatives = [r for r in long_rows if r["negative_token_reduction"]]
    nonpositive = [r for r in long_rows if r["ablated_token_count"] <= 0]

    # ---- long jsonl + csv ---------------------------------------------------
    write_verified(RESULTS / "ablation_token_counts_long.jsonl",
                   "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in long_rows))

    cols = list(long_rows[0].keys())
    buffer = [",".join(cols)]
    for row in long_rows:
        cells = []
        for col in cols:
            value = row[col]
            if col == "token_reduction_percent":
                value = f"{value:.6f}"
            text = "" if value is None else str(value)
            cells.append(f'"{text}"' if ("," in text or '"' in text) else text)
        buffer.append(",".join(cells))
    write_verified(RESULTS / "ablation_token_counts_long.csv", "\n".join(buffer) + "\n")

    # ---- wide csv, one row per variant --------------------------------------
    wide = defaultdict(dict)
    for row in long_rows:
        wide[(row["task_id"], row["ablation_variant"])][row["model_family"]] = row

    wide_cols = ["task_id", "problem_id", "category_number", "category", "ablated_sha256"]
    for key, _ in MODELS:
        wide_cols += [f"{key}_baseline_tokens", f"{key}_ablated_tokens",
                      f"{key}_tokens_removed", f"{key}_reduction_pct"]

    wide_buffer = [",".join(wide_cols)]
    wide_count = 0
    for (task_id, variant), per_model in sorted(wide.items()):
        if len(per_model) != len(MODELS):
            problems.append(f"{task_id}/{variant}: only {len(per_model)} models")
            continue
        any_row = next(iter(per_model.values()))
        cells = [task_id, any_row["problem_id"], str(any_row["category_number"]),
                 variant, any_row["ablated_sha256"]]
        for key, _ in MODELS:
            r = per_model[key]
            cells += [str(r["baseline_token_count"]), str(r["ablated_token_count"]),
                      str(r["tokens_removed"]), f"{r['token_reduction_percent']:.6f}"]
        wide_buffer.append(",".join(cells))
        wide_count += 1
    write_verified(RESULTS / "ablation_token_counts_wide.csv", "\n".join(wide_buffer) + "\n")

    # ---- report -------------------------------------------------------------
    per_model_totals = {}
    for key, label in MODELS:
        subset = [r for r in long_rows if r["model_family"] == key]
        per_model_totals[key] = {
            "rows": len(subset),
            "baseline": sum(r["baseline_token_count"] for r in subset),
            "ablated": sum(r["ablated_token_count"] for r in subset),
            "removed": sum(r["tokens_removed"] for r in subset),
        }

    lines = ["=" * 78,
             "STAGE 11 -- PER-TASK TOKEN REDUCTIONS",
             "=" * 78,
             f"baseline B(t,m)      : masked.py exactly as stored (principal investigator ruling)",
             f"expected rows        = {EXPECTED}",
             f"rows produced        = {len(long_rows)}",
             f"unique (task,category,model) keys = {len(keys)}",
             f"duplicate rows       = {duplicates}",
             f"baseline pairings    = {len(long_rows)} / {EXPECTED}",
             f"negative reductions  = {len(negatives)} (listed below; flagged, not fatal; patch 2026-11-15)",
             f"non-positive ablated counts = {len(nonpositive)}",
             f"wide rows            = {wide_count} / 3399",
             f"problems             = {len(problems)}",
             ""]
    for item in problems[:20]:
        lines.append(f"  {item}")
    for r in negatives:
        lines.append("  NEGATIVE REDUCTION (kept, flagged in the long table; tokenizer artefact: fewer characters, more tokens): "
                     f"{r['task_id']}/{r['ablation_variant']}/{r['model_family']} baseline {r['baseline_token_count']} ablated {r['ablated_token_count']}")
    lines += ["",
              f"{'model':<26}{'rows':>6}{'baseline':>12}{'ablated':>12}{'removed':>10}{'agg %':>8}"]
    for key, label in MODELS:
        t = per_model_totals[key]
        pct = 100.0 * t["removed"] / t["baseline"]
        lines.append(f"{label:<26}{t['rows']:>6}{t['baseline']:>12}{t['ablated']:>12}"
                     f"{t['removed']:>10}{pct:>8.2f}")
    lines += ["",
              "note: the per-model baseline column is the 309-task baseline summed once per",
              "category (11 x), so it is 11 x the 309-program total by construction.",
              "",
              "model generations executed = false | benchmark programs executed = false",
              "tests executed = false | evaluators executed = false"]
    ok = (len(long_rows) == EXPECTED and duplicates == 0 and not problems
          and not nonpositive and wide_count == 3399)
    lines += [f"STAGE 11 RESULT: {'PASS' if ok else 'FAIL'}", "=" * 78]

    report = "\n".join(lines) + "\n"
    write_verified(AUDITS / "token_count_integrity_report.txt", report)
    print(report)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
