#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/report_facts_bench95.py by build_model_study_bench.py (execution)
# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/report_facts_final91.py onto the 309-task bench_claude309 ablation
# by port_exec_bench_claude309.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.
"""
Data-derived facts for the two validity caveats of the ablation execution report
(rq1_bench_claude309_ablation_execution_v1).

The 56-task report writer stated these as fixed sentences ("5 of the 56 source
tasks", "61 of 2,464 responses reached the 1024-token cap").  For the 309-task
run they are recomputed here from the stored artifacts, with the same
definitions:

  copyable answers   the ground-truth block, normalised exactly as the preflight
                     normalises it (indentation and blank lines collapsed),
                     occurs verbatim in the baseline visible code; per category,
                     the number of such tasks whose ablated context still
                     contains it.
  truncation         a stored generation_metadata.json whose done_reason /
                     stop_reason / finish_reason is in {"length", "max_tokens"},
                     the same markers audit_generation_integrity_v1.py uses.

No model is called; nothing is executed.
"""
import json
from collections import Counter, defaultdict
from pathlib import Path

import ablation_kit_v1 as ak

TRUNCATION_MARKERS = {"length", "max_tokens"}
OUTPUT_CAP = 2048


def normalise_fragment(text):
    """Identical to preflight_bench_claude309_ablation_v1.normalise_fragment."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return "\n".join(lines)


def copyable_answers(config):
    categories = ak.categories(config)
    tasks_dir = ak.KIT_ROOT / "dataset" / "tasks"
    rows = ak.read_jsonl(ak.KIT_ROOT / "dataset" / "manifest.jsonl")
    affected = []
    for row in rows:
        tid = row["task_id"]
        gt = normalise_fragment(ak.safe_read(tasks_dir / tid / "ground_truth.py"))
        masked = normalise_fragment(ak.safe_read(tasks_dir / tid / "masked.py"))
        if gt and gt in masked:
            affected.append(tid)
    surviving = {}
    for category in categories:
        n = 0
        for tid in affected:
            gt = normalise_fragment(ak.safe_read(tasks_dir / tid / "ground_truth.py"))
            code = normalise_fragment(ak.safe_read(
                ak.VARIANTS_DIR / category / tid / "visible_code_ablated.py"))
            n += gt in code
        surviving[category] = n
    return {"affected_tasks": affected, "surviving": surviving,
            "total_tasks": len(rows), "categories": categories}


def truncation(configs):
    """configs: {family: config}. Returns per (family, category) counts and totals."""
    per_cell = {}
    per_category = Counter()
    per_family = Counter()
    total = 0
    units = 0
    for family, config in configs.items():
        for category in ak.categories(config):
            n = 0
            for meta_path in sorted((ak.generation_dir(config, category)).glob("*/generation_metadata.json")):
                units += 1
                m = json.loads(meta_path.read_text(encoding="utf-8"))
                reason = m.get("done_reason") or m.get("stop_reason") or m.get("finish_reason")
                if reason in TRUNCATION_MARKERS:
                    n += 1
            per_cell[(family, category)] = n
            per_category[category] += n
            per_family[family] += n
            total += n
    all_four = [c for c in per_category
                if all(per_cell[(f, c)] > 0 for f in configs)]
    return {"per_cell": per_cell, "per_category": dict(per_category),
            "per_family": dict(per_family), "total": total, "units": units,
            "categories_truncated_by_all_models": all_four, "output_cap": OUTPUT_CAP}


def group_by_survival(surviving, n_affected):
    """'3/3 in categories 01, 02; 1/3 in 05; 0/3 in 04 and 08' style grouping."""
    groups = defaultdict(list)
    for category, n in surviving.items():
        groups[n].append(category.split("_")[0])
    parts = []
    for n in sorted(groups, reverse=True):
        cats = groups[n]
        if len(cats) == 1:
            label = cats[0]
        elif len(cats) == 2:
            label = f"{cats[0]} and {cats[1]}"
        else:
            label = ", ".join(cats[:-1]) + f" and {cats[-1]}"
        word = "category" if len(cats) == 1 else "categories"
        parts.append(f"{n}/{n_affected} in {word} {label}")
    return "; ".join(parts)


def label_of(config, category):
    """Human label for a category, as used by the analysis CSVs."""
    labels = {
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
    return labels[category]
