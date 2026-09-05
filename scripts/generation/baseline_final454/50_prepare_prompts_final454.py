#!/usr/bin/env python3
"""
Build the model-facing prompts and the prepared manifest for the final-454
four-model baseline.

Derived from old_dataset_198/scripts/30_prepare_qwen_final198.py.

Changes from the final-198 preparation script, each forced by the new
dataset and each deliberate:

  1. Prompts and the prepared manifest are written OUTSIDE the benchmark,
     under experiments/final454_prompts/. The final-198 script wrote
     prompt_qwen_final.txt into each task directory and copied description
     files into the dataset, which mutates the benchmark. The final-454
     benchmark is treated as read-only.

  2. The 'Additional specification notes:' prompt section is removed. The
     final-454 description.json has no notes_for_uncertainty field, so the
     section has no source value. Every other prompt line is byte-identical
     to the final-198 template. Approved during Stage 3.

  3. Manifest field names follow the final-454 benchmark: task_id (not
     selected_task_id) and tests_path (not tests_json).

  4. The prepared manifest stores ABSOLUTE paths, removing the final-198
     requirement that every downstream script run with cwd = PROJECT_ROOT.

  5. The pilot manifest holds six tasks, two per node type, rather than the
     final-198 nine.

One prompt is built and shared by all four models, exactly as in final-198,
where every model consumed prompt_qwen_final.txt.
"""

import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import common_final454 as cf

PROMPT_VERSION = "final454_description_masked_v1"
DERIVED_FROM_PROMPT_VERSION = "final198_description_masked_v1"

PROMPTS_DIR = cf.PROMPT_ROOT / "prompts"
REPORT_PATH = cf.PROMPT_ROOT / "prepare_prompts_final454_report.json"

REQUIRED_DESCRIPTION_FIELDS = [
    "title",
    "description",
    "input_format",
    "output_format",
]

# Explicit private-artifact markers. Ordinary words such as "input" and
# "output" are allowed because they are part of the specification. Updated
# from the final-198 list to name the final-454 private artefacts.
FORBIDDEN_PROMPT_MARKERS = [
    "ground_truth.py",
    "original.py",
    "tests.json",
    "metadata.json",
    "manifest.jsonl",
    '"expected_output"',
    "expected_output_b64",
    "expected_output_sha256",
    "mask_body_lines_executed",
    "ground_truth_sha256",
    "expected_output_oracle",
    "behavioral evidence:",
]


def sha256_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def normalize_description(description, task_id):
    if not isinstance(description, dict):
        raise RuntimeError(f"{task_id}: description.json is not a JSON object")

    missing = [
        field
        for field in REQUIRED_DESCRIPTION_FIELDS
        if field not in description
    ]

    if missing:
        raise RuntimeError(f"{task_id}: description missing fields: {missing}")

    normalized = {}

    for field in REQUIRED_DESCRIPTION_FIELDS:
        value = description.get(field, "")

        if value is None:
            value = ""

        if not isinstance(value, str):
            value = str(value)

        normalized[field] = value.strip()

    if not normalized["title"]:
        raise RuntimeError(f"{task_id}: empty description title")

    if not normalized["description"]:
        raise RuntimeError(f"{task_id}: empty problem description")

    return normalized


def build_prompt(description, masked_code):
    """
    The final-198 template with the notes section removed.

    Compare old_dataset_198/scripts/30_prepare_qwen_final198.py
    build_qwen_prompt: the only difference is the deleted
    'Additional specification notes:' block.
    """
    return (
        "Complete the missing code in the Python program.\n\n"
        "Problem title:\n"
        f"{description['title']}\n\n"
        "Problem description:\n"
        f"{description['description']}\n\n"
        "Input format:\n"
        f"{description['input_format']}\n\n"
        "Output format:\n"
        f"{description['output_format']}\n\n"
        "The Python program contains exactly one [MASK] placeholder.\n"
        "Return only the Python code that should replace the placeholder.\n"
        "Do not return Markdown fences, explanations, or the complete program.\n"
        "Preserve the indentation required by the surrounding Python code.\n\n"
        "Python program:\n"
        "```python\n"
        f"{masked_code.rstrip()}\n"
        "```\n"
    )


def select_balanced_pilot(rows, per_node_type):
    """
    Select per_node_type tasks for each of If, For and While.

    Positions are cycled so the pilot covers first, mid and last masks.
    Within a group the task closest to the median prompt size is chosen,
    which is the final-198 selection rule.
    """
    node_order = ["If", "For", "While"]
    position_order = ["first", "mid", "last"]

    selected = []
    selected_ids = set()

    for node_type in node_order:
        node_selected = []

        for position_index in range(per_node_type):
            position = position_order[position_index % len(position_order)]

            candidates = [
                row
                for row in rows
                if row["node_type"] == node_type
                and row["mask_position_bin"] == position
                and row["task_id"] not in selected_ids
            ]

            if not candidates:
                continue

            candidates.sort(
                key=lambda row: (row["prompt_char_count"], row["task_id"])
            )

            chosen = candidates[len(candidates) // 2]
            node_selected.append(chosen)
            selected_ids.add(chosen["task_id"])

        if len(node_selected) < per_node_type:
            remaining = [
                row
                for row in rows
                if row["node_type"] == node_type
                and row["task_id"] not in selected_ids
            ]

            remaining.sort(
                key=lambda row: (row["prompt_char_count"], row["task_id"])
            )

            while len(node_selected) < per_node_type and remaining:
                chosen = remaining.pop(len(remaining) // 2)
                node_selected.append(chosen)
                selected_ids.add(chosen["task_id"])

        if len(node_selected) != per_node_type:
            raise RuntimeError(
                f"Could not select {per_node_type} pilot tasks for {node_type}"
            )

        selected.extend(node_selected)

    return selected


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", default=str(cf.BENCHMARK_MANIFEST))
    parser.add_argument("--pilot-per-node-type", type=int, default=2)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    manifest_path = Path(args.manifest)

    if not manifest_path.exists():
        raise FileNotFoundError(manifest_path)

    rows = cf.read_jsonl(manifest_path)

    if len(rows) != cf.EXPECTED_TASK_COUNT:
        raise RuntimeError(
            f"Expected {cf.EXPECTED_TASK_COUNT} manifest rows, "
            f"found {len(rows)}"
        )

    PROMPTS_DIR.mkdir(parents=True, exist_ok=True)

    prepared_rows = []
    counters = Counter()
    prompt_sizes = []
    estimated_token_counts = []
    leakage_findings = []

    for source_row in rows:
        task_id = source_row.get("task_id")

        if not task_id:
            raise RuntimeError("Manifest row does not contain task_id")

        masked_path = cf.resolve_benchmark_path(source_row.get("masked_path"))
        description_path = cf.resolve_benchmark_path(
            source_row.get("description_path")
        )
        tests_path = cf.resolve_benchmark_path(source_row.get("tests_path"))
        original_path = cf.resolve_benchmark_path(
            source_row.get("original_path")
        )
        ground_truth_path = cf.resolve_benchmark_path(
            source_row.get("ground_truth_path")
        )

        for label, path in [
            ("masked.py", masked_path),
            ("description.json", description_path),
            ("tests.json", tests_path),
        ]:
            if path is None or not path.exists():
                raise RuntimeError(f"{task_id}: missing {label}: {path}")

        if masked_path.parent.name != task_id:
            raise RuntimeError(
                f"{task_id}: masked path belongs to {masked_path.parent.name}"
            )

        # The private artefacts must exist, and must never be read into a
        # prompt. Presence is checked; contents are not touched.
        for label, path in [
            ("original.py", original_path),
            ("ground_truth.py", ground_truth_path),
        ]:
            if path is None or not path.exists():
                raise RuntimeError(
                    f"{task_id}: private file missing: {label}: {path}"
                )

        raw_description = json.loads(
            description_path.read_text(encoding="utf-8")
        )
        description = normalize_description(raw_description, task_id)

        masked_code = cf.safe_read(masked_path)

        mask_count = masked_code.count("[MASK]")
        if mask_count != 1:
            raise RuntimeError(
                f"{task_id}: expected exactly one [MASK], found {mask_count}"
            )

        tests = cf.load_tests(tests_path)

        if len(tests) != cf.EXPECTED_TESTS_PER_TASK:
            raise RuntimeError(
                f"{task_id}: expected {cf.EXPECTED_TESTS_PER_TASK} tests, "
                f"found {len(tests)}"
            )

        prompt = build_prompt(description, masked_code)

        lower_prompt = prompt.lower()
        task_leakage = [
            marker
            for marker in FORBIDDEN_PROMPT_MARKERS
            if marker.lower() in lower_prompt
        ]

        if task_leakage:
            leakage_findings.append(
                {"task_id": task_id, "markers": task_leakage}
            )

        task_prompt_dir = PROMPTS_DIR / task_id
        task_prompt_dir.mkdir(parents=True, exist_ok=True)
        prompt_path = task_prompt_dir / "prompt_final454.txt"

        if prompt_path.exists() and not args.force:
            existing = prompt_path.read_text(encoding="utf-8")
            if existing != prompt:
                raise RuntimeError(
                    f"{task_id}: existing prompt differs from the rebuilt "
                    "prompt. Rerun with --force to overwrite deliberately."
                )
        else:
            prompt_path.write_text(prompt, encoding="utf-8")

        prompt_char_count = len(prompt)
        estimated_tokens = round(prompt_char_count / 4)

        prompt_sizes.append(prompt_char_count)
        estimated_token_counts.append(estimated_tokens)

        node_type = source_row.get("node_type")

        if node_type not in {"If", "For", "While"}:
            raise RuntimeError(
                f"{task_id}: unexpected node type {node_type!r}"
            )

        original_position = source_row.get("mask_position_bin")
        normalized_position = cf.normalize_position_bin(
            original_position, task_id
        )

        prepared_rows.append(
            {
                "task_id": task_id,
                "problem_id": source_row.get("problem_id"),
                "source_file_path": source_row.get("source_file_path"),
                "node_type": node_type,
                "parent_node_type": source_row.get("parent_node_type"),
                "mask_position_bin": normalized_position,
                "mask_position_bin_original": original_position,
                "mask_line_count": source_row.get("mask_line_count"),
                "final_test_count": source_row.get("final_test_count"),
                "mask_covering_test_count": source_row.get(
                    "mask_covering_test_count"
                ),
                "masked_path": str(masked_path),
                "tests_path": str(tests_path),
                "description_path": str(description_path),
                "final_prompt_path": str(prompt_path),
                "prompt_version": PROMPT_VERSION,
                "derived_from_prompt_version": DERIVED_FROM_PROMPT_VERSION,
                "prompt_char_count": prompt_char_count,
                "prompt_estimated_tokens_chars_div_4": estimated_tokens,
                "prompt_sha256": sha256_text(prompt),
                "masked_code_sha256": sha256_text(masked_code),
                "description_sha256": sha256_text(
                    description_path.read_text(encoding="utf-8")
                ),
                "evaluated_model_sees_original": False,
                "evaluated_model_sees_ground_truth": False,
                "evaluated_model_sees_tests": False,
                "evaluated_model_sees_metadata": False,
                "evaluated_model_input_files": [
                    str(description_path),
                    str(masked_path),
                ],
            }
        )

        counters["prompts_created"] += 1
        counters["five_test_tasks"] += 1
        counters["single_mask_tasks"] += 1
        counters["original_files_present"] += 1
        counters["ground_truth_files_present"] += 1

    task_ids = [row["task_id"] for row in prepared_rows]

    if len(set(task_ids)) != cf.EXPECTED_TASK_COUNT:
        duplicates = [
            task_id
            for task_id, count in Counter(task_ids).items()
            if count > 1
        ]
        raise RuntimeError(f"Duplicate task IDs found: {duplicates}")

    if leakage_findings:
        raise RuntimeError(
            "Explicit private-artifact markers were found in "
            f"{len(leakage_findings)} prompts:\n"
            + json.dumps(leakage_findings[:20], indent=2)
        )

    cf.write_jsonl(cf.PREPARED_MANIFEST, prepared_rows)

    pilot_rows = select_balanced_pilot(
        prepared_rows, args.pilot_per_node_type
    )
    cf.write_jsonl(cf.PILOT_MANIFEST, pilot_rows)

    node_distribution = Counter(row["node_type"] for row in prepared_rows)
    position_distribution = Counter(
        row["mask_position_bin"] for row in prepared_rows
    )

    context_warning_tasks = [
        {
            "task_id": row["task_id"],
            "estimated_tokens": row["prompt_estimated_tokens_chars_div_4"],
            "prompt_chars": row["prompt_char_count"],
        }
        for row in prepared_rows
        if row["prompt_estimated_tokens_chars_div_4"] > 32768
    ]

    report = {
        "input_manifest": str(manifest_path),
        "prepared_manifest": str(cf.PREPARED_MANIFEST),
        "pilot_manifest": str(cf.PILOT_MANIFEST),
        "prompts_dir": str(PROMPTS_DIR),
        "prompt_version": PROMPT_VERSION,
        "derived_from_prompt_version": DERIVED_FROM_PROMPT_VERSION,
        "prompt_template_changes": [
            "Removed the 'Additional specification notes:' section because "
            "the final-454 description.json has no notes_for_uncertainty "
            "field."
        ],
        "manifest_rows": len(prepared_rows),
        "unique_task_ids": len(set(task_ids)),
        "prompts_created": counters["prompts_created"],
        "five_test_tasks": counters["five_test_tasks"],
        "single_mask_tasks": counters["single_mask_tasks"],
        "original_files_present": counters["original_files_present"],
        "ground_truth_files_present": counters["ground_truth_files_present"],
        "explicit_leakage_marker_findings": len(leakage_findings),
        "node_distribution": dict(sorted(node_distribution.items())),
        "position_distribution": dict(sorted(position_distribution.items())),
        "minimum_prompt_chars": min(prompt_sizes),
        "maximum_prompt_chars": max(prompt_sizes),
        "minimum_estimated_tokens_chars_div_4": min(estimated_token_counts),
        "maximum_estimated_tokens_chars_div_4": max(estimated_token_counts),
        "estimated_over_32768_context_tasks": context_warning_tasks,
        "pilot_size": len(pilot_rows),
        "pilot_tasks": [
            {
                "task_id": row["task_id"],
                "node_type": row["node_type"],
                "mask_position_bin": row["mask_position_bin"],
                "prompt_chars": row["prompt_char_count"],
            }
            for row in pilot_rows
        ],
    }

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print("=" * 72)
    print("FINAL-454 PROMPT PREPARATION COMPLETE")
    print("=" * 72)
    print(f"Manifest rows:              {len(prepared_rows)}")
    print(f"Unique task IDs:            {len(set(task_ids))}")
    print(f"Prompts created:            {counters['prompts_created']}")
    print(f"Tasks with five tests:      {counters['five_test_tasks']}")
    print(f"Tasks with one [MASK]:      {counters['single_mask_tasks']}")
    print(f"Private originals present:  {counters['original_files_present']}")
    print(f"Ground truths present:      {counters['ground_truth_files_present']}")
    print("Explicit leakage markers:   0")
    print()
    print(f"Node distribution:          {dict(node_distribution)}")
    print(f"Position distribution:      {dict(position_distribution)}")
    print()
    print(
        "Prompt character range:     "
        f"{min(prompt_sizes):,} to {max(prompt_sizes):,}"
    )
    print(
        "Estimated token range:      "
        f"{min(estimated_token_counts):,} to "
        f"{max(estimated_token_counts):,}"
    )
    print(f"Estimated >32,768 tasks:    {len(context_warning_tasks)}")
    print()
    print(f"Prepared manifest:\n  {cf.PREPARED_MANIFEST}")
    print(f"Pilot manifest:\n  {cf.PILOT_MANIFEST}")
    print(f"Report:\n  {REPORT_PATH}")
    print()
    print("Pilot tasks:")
    for row in pilot_rows:
        print(
            f"  {row['task_id']}  "
            f"{row['node_type']:<5}  "
            f"{row['mask_position_bin']:<5}  "
            f"chars={row['prompt_char_count']:,}"
        )


if __name__ == "__main__":
    main()
