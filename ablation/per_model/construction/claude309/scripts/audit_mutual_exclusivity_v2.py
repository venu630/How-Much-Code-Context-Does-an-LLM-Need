#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/scripts/audit_mutual_exclusivity_v2.py by build_model_study_bench.py (construction)
# PORTED 2026-11-14 from ablation_dataset_final91/scripts/audit_mutual_exclusivity_v2.py (sha256 a1080cb75b34c1c94b5590185564fc429d0a83ad1c52b79c3b2ef6d5ff12303e) onto the
# 309-task bench_claude309 kit by port_construction_bench_claude309.py; mechanical path/count substitutions only
# (plus the documented pre-construction-digest adaptation in audit_source_integrity_v2.py), see scripts/PORT_LOG.json.
# PORTED 2026-10-28 from ablation_dataset/scripts/audit_mutual_exclusivity_v2.py (sha256 e26f1e09ad6dc60d) onto the
# 309-task final_dataset kit by port_ablation_scripts_bench_claude309.py; mechanical path/count
# substitutions only, see scripts/PORT_LOG.json.
"""
Stage 7 -- pre-transformation mutual-exclusivity audit.

Reads the frozen ownership map written in Stage 6 (auditing the artefact on
disk, not the in-memory engine) and performs, for each of the 309 tasks, all
C(11,2) = 55 pairwise category span intersections: 309 x 55 = 16,995 checks.

Required outcome: 0 overlap violations.  Nothing is transformed and no
ownership is recomputed or adjusted.  If a violation is found it is reported
with full context and the audit exits non-zero.

No model, benchmark program, test or evaluator is executed.
"""

import hashlib
import itertools
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path("<SERVER_ROOT>/ablation_dataset_bench_claude309")
sys.path.insert(0, str(ROOT / "scripts"))

from bench_claude309_ownership_v2 import CATEGORIES, CATEGORY_NAME  # noqa: E402

KIT = Path("<SERVER_ROOT>/solved_kit_bench_claude309")
OWNERSHIP = ROOT / "ownership" / "baseline_ownership.jsonl"
SUMMARY = ROOT / "ownership" / "baseline_ownership_summary.jsonl"
OUT_DIR = ROOT / "audits" / "mutual_exclusivity"

MARKER = "Python program:\n```python\n"
SUFFIX = "\n```\n"


def write_verified(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    if path.read_bytes() != data:
        raise IOError(f"verified write failed for {path}")
    return hashlib.sha256(data).hexdigest()


def write_jsonl_verified(path, rows):
    return write_verified(path, "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))


def visible_code(task_id):
    prompt = (KIT / "prompts" / task_id / "prompt.txt").read_text(encoding="utf-8")
    cut = prompt.index(MARKER) + len(MARKER)
    return prompt[cut:len(prompt) - len(SUFFIX)]


def normalise(spans):
    cleaned = sorted((s, e) for s, e in spans if e > s)
    merged = []
    for start, end in cleaned:
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged


def intersect(left, right):
    """Sweep both normalised span lists once."""
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        start = max(left[i][0], right[j][0])
        end = min(left[i][1], right[j][1])
        if end > start:
            result.append((start, end))
        if left[i][1] <= right[j][1]:
            i += 1
        else:
            j += 1
    return result


def main():
    spans_by_task = defaultdict(lambda: defaultdict(list))
    detail_by_task = defaultdict(lambda: defaultdict(list))

    with OWNERSHIP.open(encoding="utf-8") as handle:
        for line in handle:
            row = json.loads(line)
            key = (row["source_span_start"], row["source_span_end"])
            spans_by_task[row["task_id"]][row["category_number"]].append(key)
            detail_by_task[row["task_id"]][row["category_number"]].append(row)

    summary_rows = [json.loads(l) for l in SUMMARY.read_text().splitlines() if l.strip()]
    task_ids = []
    for row in summary_rows:
        if row["task_id"] not in task_ids:
            task_ids.append(row["task_id"])

    numbers = [number for number, _, _ in CATEGORIES]
    pairs = list(itertools.combinations(numbers, 2))

    checks = 0
    violations = []
    per_task_rows = []

    for task_id in task_ids:
        code = visible_code(task_id)
        owned = {number: normalise(spans_by_task[task_id].get(number, []))
                 for number in numbers}

        # self-consistency: a category must not overlap itself
        for number in numbers:
            raw = sorted(spans_by_task[task_id].get(number, []))
            for left, right in zip(raw, raw[1:]):
                if left[1] > right[0] and left != right:
                    violations.append({
                        "task_id": task_id, "category_a": number, "category_b": number,
                        "kind": "intra_category_overlap",
                        "span": [max(left[0], right[0]), min(left[1], right[1])],
                    })

        task_violations = 0
        for left, right in pairs:
            checks += 1
            shared = intersect(owned[left], owned[right])
            if not shared:
                continue
            task_violations += len(shared)
            for start, end in shared:
                line = code.count("\n", 0, start) + 1
                column = start - (code.rfind("\n", 0, start) + 1)
                violations.append({
                    "task_id": task_id,
                    "category_a": left,
                    "category_a_name": CATEGORY_NAME[left],
                    "category_b": right,
                    "category_b_name": CATEGORY_NAME[right],
                    "kind": "cross_category_overlap",
                    "overlap_span": [start, end],
                    "overlap_text": code[start:end],
                    "start_line": line,
                    "start_column": column,
                    "context": code[max(0, start - 60):end + 60],
                    "category_a_constructs": sorted({
                        r["construct_type"] for r in detail_by_task[task_id][left]
                        if r["source_span_start"] < end and r["source_span_end"] > start}),
                    "category_b_constructs": sorted({
                        r["construct_type"] for r in detail_by_task[task_id][right]
                        if r["source_span_start"] < end and r["source_span_end"] > start}),
                })

        per_task_rows.append({
            "task_id": task_id,
            "category_pairs_checked": len(pairs),
            "overlap_violations": task_violations,
            "owned_span_total": sum(len(v) for v in spans_by_task[task_id].values()),
            "visible_code_chars": len(code),
        })

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    digests = {
        "stage7_pairwise_per_task.jsonl":
            write_jsonl_verified(OUT_DIR / "stage7_pairwise_per_task.jsonl", per_task_rows),
        "stage7_violations.jsonl":
            write_jsonl_verified(OUT_DIR / "stage7_violations.jsonl", violations),
    }

    lines = []
    lines.append("=" * 78)
    lines.append("STAGE 7 -- PRE-TRANSFORMATION MUTUAL-EXCLUSIVITY AUDIT")
    lines.append("=" * 78)
    lines.append(f"ownership map            : {OWNERSHIP}")
    lines.append(f"tasks_checked            = {len(task_ids)}")
    lines.append(f"category_pairs_checked_per_task = {len(pairs)}")
    lines.append(f"pairwise_ownership_checks = {checks}")
    lines.append(f"overlap_violations        = {len(violations)}")
    lines.append("")
    lines.append(f"expected checks: {len(task_ids)} x {len(pairs)} = "
                 f"{len(task_ids) * len(pairs)}")
    lines.append(f"actual checks  : {checks}")
    lines.append("")
    if violations:
        lines.append("VIOLATIONS (first 25):")
        for item in violations[:25]:
            lines.append(f"  {item['task_id']} "
                         f"{item.get('category_a'):02d}x{item.get('category_b'):02d} "
                         f"span={item.get('overlap_span')} "
                         f"line={item.get('start_line')} "
                         f"text={item.get('overlap_text', '')!r}")
    else:
        lines.append("No category pair shares a single source character in any task.")
    lines.append("")
    for name, digest in digests.items():
        lines.append(f"{name}: {digest}")
    lines.append("")
    lines.append("nothing transformed; no ownership recomputed or adjusted")
    lines.append("models executed: False | task programs executed: False | "
                 "tests executed: False | evaluators executed: False")
    lines.append(f"STAGE 7 RESULT: {'PASS' if not violations else 'FAIL'}")
    lines.append("=" * 78)

    report = "\n".join(lines) + "\n"
    write_verified(OUT_DIR / "stage7_mutual_exclusivity_report.txt", report)
    print(report)
    return 0 if not violations else 1


if __name__ == "__main__":
    sys.exit(main())
