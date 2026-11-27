#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/scripts/build_baseline_ownership_v2.py by build_model_study_bench.py (construction)
# PORTED 2026-11-14 from ablation_dataset_final91/scripts/build_baseline_ownership_v2.py (sha256 3ff4eabdbbc53f3a236381fd412c94b082370c8391790784dc17b7e6abeeba33) onto the
# 309-task bench_claude309 kit by port_construction_bench_claude309.py; mechanical path/count substitutions only
# (plus the documented pre-construction-digest adaptation in audit_source_integrity_v2.py), see scripts/PORT_LOG.json.
# PORTED 2026-10-28 from ablation_dataset/scripts/build_baseline_ownership_v2.py (sha256 5c38517dc7ec0d74) onto the
# 309-task final_dataset kit by port_ablation_scripts_bench_claude309.py; mechanical path/count
# substitutions only, see scripts/PORT_LOG.json.
"""
Stage 6 -- frozen baseline ownership maps for the 309 common-solved tasks.

Reads the 309-task kit read-only, computes ownership ONCE per task from the
baseline visible source, and writes auditable ownership artefacts.  Runs the
§12 completeness check (detector presence vs owned spans).

No model, benchmark program, test or evaluator is executed.
"""

import ast
import hashlib
import io
import json
import os
import re
import sys
import tokenize
from collections import Counter
from pathlib import Path

ROOT = Path("<SERVER_ROOT>/ablation_dataset_bench_claude309")
sys.path.insert(0, str(ROOT / "scripts"))

from bench_claude309_ownership_v2 import (  # noqa: E402
    CATEGORIES, CATEGORY_NAME, VARIANT_NAME, IO_NAMES, OPERATION_TYPES,
    ASSIGNMENT_TYPES, DEFINITION_TYPES, HORIZONTAL_WHITESPACE,
    compute_ownership, is_original_blank_line, replace_mask_with_pass,
    split_line_content_and_ending, OwnershipError,
)

KIT = Path("<SERVER_ROOT>/solved_kit_bench_claude309")
MANIFEST = KIT / "dataset" / "manifest.jsonl"

OWN_DIR = ROOT / "ownership"
AUDIT_DIR = ROOT / "audits" / "ownership_completeness"

MARKER = "Python program:\n```python\n"
SUFFIX = "\n```\n"


def sha_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def write_verified(path, text):
    """Write, fsync, read back and compare -- the network disk has silently lost blocks before."""
    path.parent.mkdir(parents=True, exist_ok=True)
    data = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    back = path.read_bytes()
    if back != data:
        raise IOError(f"verified write failed for {path}: "
                      f"wrote {len(data)} bytes, read back {len(back)}")
    return hashlib.sha256(data).hexdigest()


def write_jsonl_verified(path, rows):
    return write_verified(path, "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))


def split_prompt(prompt, task_id):
    if prompt.count(MARKER) != 1 or not prompt.endswith(SUFFIX):
        raise ValueError(f"{task_id}: unexpected prompt wrapper")
    cut = prompt.index(MARKER) + len(MARKER)
    prefix = prompt[:cut]
    visible = prompt[cut:len(prompt) - len(SUFFIX)]
    assert prefix + visible + SUFFIX == prompt
    return prefix, visible, SUFFIX


class LineIndex:
    def __init__(self, code):
        self.starts = []
        current = 0
        for line in code.splitlines(keepends=True):
            self.starts.append(current)
            current += len(line)
        if not self.starts:
            self.starts.append(0)

    def locate(self, offset):
        low, high = 0, len(self.starts) - 1
        while low < high:
            mid = (low + high + 1) // 2
            if self.starts[mid] <= offset:
                low = mid
            else:
                high = mid - 1
        return low + 1, offset - self.starts[low]


def detect_presence(visible_code):
    """Independent presence detector, mirroring the benchmark's category definitions."""
    parsing = replace_mask_with_pass(visible_code)
    tree = ast.parse(parsing)
    tokens = list(tokenize.generate_tokens(io.StringIO(parsing).readline))
    lines = visible_code.splitlines(keepends=True)

    def call_name(node):
        if isinstance(node, ast.Name):
            return node.id
        if isinstance(node, ast.Attribute):
            return node.attr
        return ""

    nodes = list(ast.walk(tree))
    present = {
        1: any(isinstance(n, (ast.Import, ast.ImportFrom)) for n in nodes),
        2: any(isinstance(n, ASSIGNMENT_TYPES) for n in tree.body),
        3: any(isinstance(n, DEFINITION_TYPES) for n in nodes),
        4: any(isinstance(n, ast.If) for n in nodes),
        5: any(isinstance(n, (ast.For, ast.AsyncFor, ast.While)) for n in nodes),
        6: any(isinstance(n, ast.Call) and call_name(n.func) in IO_NAMES for n in nodes),
        7: any(isinstance(n, (ast.Return, ast.Raise, ast.Break, ast.Continue)) for n in nodes),
        8: any(isinstance(n, ASSIGNMENT_TYPES + OPERATION_TYPES) for n in nodes),
        9: any(t.type == tokenize.COMMENT for t in tokens),
        10: any(is_original_blank_line(line) for line in lines),
        11: False,
    }
    for line in lines:
        content, _ = split_line_content_and_ending(line)
        if content.strip() in ("", "[MASK]"):
            continue
        indent = len(content) - len(content.lstrip(" \t\f"))
        for match in HORIZONTAL_WHITESPACE.finditer(content):
            if match.start() >= indent:
                present[11] = True
                break
        if present[11]:
            break
    return present


def main():
    rows = [json.loads(line) for line in MANIFEST.read_text().splitlines() if line.strip()]
    if len(rows) != 309:
        raise SystemExit(f"expected 309 manifest rows, found {len(rows)}")

    span_rows = []
    summary_rows = []
    carveout_rows = []
    failures = []

    per_category = {number: Counter() for number, _, _ in CATEGORIES}
    tasks_with_spans = {number: 0 for number, _, _ in CATEGORIES}
    tasks_detector_present = {number: 0 for number, _, _ in CATEGORIES}
    zero_effect = []
    mismatches = []

    for row in rows:
        task_id = row["task_id"]
        prompt_path = KIT / "prompts" / task_id / "prompt.txt"
        prompt = prompt_path.read_text(encoding="utf-8")
        _, visible, _ = split_prompt(prompt, task_id)

        index = LineIndex(visible)
        try:
            analysis, ownership = compute_ownership(visible)
        except (OwnershipError, SyntaxError, ValueError) as exc:
            failures.append({"task_id": task_id, "error": f"{type(exc).__name__}: {exc}"})
            print(f"  FAILED {task_id}: {type(exc).__name__}: {exc}")
            continue

        presence = detect_presence(visible)

        for number, name, variant in CATEGORIES:
            payload = ownership[number]
            present = presence[number]
            count = payload["owned_span_count"]

            if present:
                tasks_detector_present[number] += 1
            if count:
                tasks_with_spans[number] += 1
            if present and count == 0:
                zero_effect.append({"task_id": task_id, "category_number": number,
                                    "category_name": name})
            if (not present) and count:
                mismatches.append({"task_id": task_id, "category_number": number,
                                   "reason": "owned spans without detector presence"})
            if (not present) and count == 0:
                mismatches.append({"task_id": task_id, "category_number": number,
                                   "reason": "category absent from visible code"})

            per_category[number]["spans"] += count
            per_category[number]["bytes"] += payload["owned_byte_count"]

            for entry in payload["spans"]:
                start, end = entry["span"]
                start_line, start_column = index.locate(start)
                end_line, end_column = index.locate(end)
                span_rows.append({
                    "task_id": task_id,
                    "problem_id": row["problem_id"],
                    "category_number": number,
                    "category_name": name,
                    "ablation_variant": variant,
                    "source_span_start": start,
                    "source_span_end": end,
                    "byte_start": len(visible[:start].encode("utf-8")),
                    "byte_end": len(visible[:end].encode("utf-8")),
                    "start_line": start_line,
                    "start_column": start_column,
                    "end_line": end_line,
                    "end_column": end_column,
                    "original_text": entry["text"],
                    "ownership_reason": entry["reason"],
                    "construct_type": entry["construct"],
                    "parent_construct": entry.get("multiline"),
                })

            for carve in payload["option_b_carveouts"]:
                carveout_rows.append({"task_id": task_id, **carve})

            summary_rows.append({
                "task_id": task_id,
                "problem_id": row["problem_id"],
                "category_number": number,
                "category_name": name,
                "ablation_variant": variant,
                "category_present_by_detector": present,
                "owned_span_count": count,
                "owned_byte_count": payload["owned_byte_count"],
                "option_b_carveout_count": len(payload["option_b_carveouts"]),
                "baseline_visible_code_sha256": sha_text(visible),
            })

    OWN_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)

    hashes = {
        "baseline_ownership.jsonl": write_jsonl_verified(
            OWN_DIR / "baseline_ownership.jsonl", span_rows),
        "baseline_ownership_summary.jsonl": write_jsonl_verified(
            OWN_DIR / "baseline_ownership_summary.jsonl", summary_rows),
        "option_b_carveouts.jsonl": write_jsonl_verified(
            OWN_DIR / "option_b_carveouts.jsonl", carveout_rows),
    }

    lines = []
    lines.append("=" * 78)
    lines.append("STAGE 6 -- FROZEN BASELINE OWNERSHIP, 309 COMMON-SOLVED TASKS")
    lines.append("=" * 78)
    lines.append(f"source manifest : {MANIFEST}")
    lines.append(f"tasks processed : {len(rows) - len(failures)} / {len(rows)}")
    lines.append(f"ownership failures: {len(failures)}")
    lines.append(f"total owned spans : {len(span_rows)}")
    lines.append(f"total owned bytes : {sum(c['bytes'] for c in per_category.values())}")
    lines.append(f"option B carve-outs: {len(carveout_rows)}")
    lines.append("")
    lines.append(f"{'cat':<4}{'name':<36}{'detect':>7}{'spans>0':>9}"
                 f"{'spans':>8}{'bytes':>9}{'zero':>6}")
    for number, name, _ in CATEGORIES:
        zeros = sum(1 for z in zero_effect if z["category_number"] == number)
        lines.append(f"{number:02d}  {name:<36}{tasks_detector_present[number]:>7}"
                     f"{tasks_with_spans[number]:>9}{per_category[number]['spans']:>8}"
                     f"{per_category[number]['bytes']:>9}{zeros:>6}")
    lines.append("")
    lines.append(f"zero-effect task/category pairs (present but unowned): {len(zero_effect)}")
    for item in zero_effect[:20]:
        lines.append(f"  {item['task_id']} {item['category_number']:02d} "
                     f"{item['category_name']}")
    lines.append(f"detector/ownership mismatches: {len(mismatches)}")
    for item in mismatches[:20]:
        lines.append(f"  {item['task_id']} {item['category_number']:02d} {item['reason']}")
    lines.append("")
    for name, digest in hashes.items():
        lines.append(f"{name}: {digest}")
    lines.append("")
    lines.append("models executed: False | task programs executed: False | "
                 "tests executed: False | evaluators executed: False")
    ok = not failures and not zero_effect and not mismatches
    lines.append(f"STAGE 6 RESULT: {'PASS' if ok else 'ATTENTION REQUIRED'}")
    lines.append("=" * 78)

    report = "\n".join(lines) + "\n"
    write_verified(AUDIT_DIR / "stage6_ownership_completeness_report.txt", report)
    write_jsonl_verified(AUDIT_DIR / "stage6_zero_effect.jsonl", zero_effect)
    write_jsonl_verified(AUDIT_DIR / "stage6_mismatches.jsonl", mismatches)
    write_jsonl_verified(AUDIT_DIR / "stage6_failures.jsonl", failures)
    print(report)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
