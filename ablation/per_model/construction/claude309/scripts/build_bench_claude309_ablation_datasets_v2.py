#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/scripts/build_bench95_ablation_datasets_v2.py by build_model_study_bench.py (construction)
# PORTED 2026-11-14 from ablation_dataset_final91/scripts/build_final91_ablation_datasets_v2.py (sha256 c69dc7c580de9de973cb8c5f667d0575d18d69cb6cce4006835cb385f2539b7a) onto the
# 309-task bench_claude309 kit by port_construction_bench_claude309.py; mechanical path/count substitutions only
# (plus the documented pre-construction-digest adaptation in audit_source_integrity_v2.py), see scripts/PORT_LOG.json.
# PORTED 2026-10-28 from ablation_dataset/scripts/build_final56_ablation_datasets_v2.py (sha256 5fd470e2409f2ce2) onto the
# 309-task final_dataset kit by port_ablation_scripts_bench_claude309.py; mechanical path/count
# substitutions only, see scripts/PORT_LOG.json.
"""
Stage 8/9 -- versioned ablation builder for the final-309 RQ1 category ablation.

Derived from the validated 351-task builders in old_dataset_198/scripts/:

    28e / 28k / 28p / 28t / 28x   dataset creation for categories 01-05
    28aq / 28at / 28aw / 28az /   mutually exclusive replacement builders for
    28bc / 28bf                   categories 06-11
    35a_prepare_final198_ablation_copy.py   output layout and manifest shape

UNCHANGED METHODOLOGY
    Category definitions, detectors, ownership rules, precedence, nested
    carve-outs, span-level deletion semantics and prompt-wrapper preservation
    are those of the 351-task implementation, recovered in Stage 3 and
    implemented in bench_claude309_ownership_v2.py.

NECESSARY ADAPTATIONS (each forced by the new benchmark, none methodological)
    1. Prompt wrapper.  The 351-task prompts wrapped visible code in
       <INCOMPLETE_CODE> ... </INCOMPLETE_CODE>.  The final-309 prompts use the
       final454_description_masked_v1 template: the split point is the literal
       "Python program:\\n```python\\n" and the suffix is "\\n```\\n".  Only the
       extraction/reassembly shim changes; the transformation is untouched.
    2. Manifest field names follow the final-309 benchmark (task_id, tests_path,
       masked_path, ...) rather than selected_task_id / tests_json.
    3. PROJECT_ROOT.  Every historical 28* script hard-codes a path that now
       holds a different project, so paths are re-rooted, never edited in place.
    4. Option B precedence completion, approved 2026-08-12 -- see
       bench_claude309_ownership_v2.py.
    5. Writes are fsynced and read back, because the network disk has silently dropped
       buffered blocks on this project before.

Every one of the 3399 variants is generated INDEPENDENTLY from the same baseline
visible program.  Ownership is computed once per task and never recomputed
after a transformation.

No model, benchmark program, test or evaluator is executed.
"""

import argparse
import hashlib
import json
import os
import sys
from collections import Counter
from pathlib import Path

ROOT = Path("<SERVER_ROOT>/ablation_dataset_bench_claude309")
sys.path.insert(0, str(ROOT / "scripts"))

from bench_claude309_ownership_v2 import (  # noqa: E402
    CATEGORIES, CATEGORY_NAME, VARIANT_NAME,
    compute_ownership, transform, apply_edits, normalise, subtract, intersect,
)

KIT = Path("<SERVER_ROOT>/solved_kit_bench_claude309")
MANIFEST = KIT / "dataset" / "manifest.jsonl"
KIT_PROMPT_MANIFEST = KIT / "manifest_with_prompts.jsonl"

DATASETS = ROOT / "datasets"
LOGS = ROOT / "logs"
OWNERSHIP_SUMMARY = ROOT / "ownership" / "baseline_ownership_summary.jsonl"

MARKER = "Python program:\n```python\n"
SUFFIX = "\n```\n"

VISIBLE_FILENAME = "visible_code_ablated.py"
PROMPT_FILENAME = "prompt.txt"

# Edit operations that legitimately write text back, beyond pure deletion.
# Each is inherited from the named historical builder.
DECLARED_OPERATIONS = {
    1: {"import_line_deleted", "import_removed_comment_preserved",
        "import_removed_structural_pass_inserted"},
    2: {"global_line_deleted", "multiline_global_deleted",
        "globals_removed_comment_preserved", "global_removed_io_preserved"},
    3: {"header_line_deleted", "inline_body_preserved", "header_comment_preserved"},
    4: {"header_line_deleted", "inline_body_preserved", "header_comment_preserved"},
    5: {"header_line_deleted", "inline_body_preserved", "header_comment_preserved"},
}
# The only literal text any category may introduce, and only for category 01.
STRUCTURAL_PASS_TOKEN = "pass"


def sha_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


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


def split_prompt(prompt, task_id):
    if prompt.count(MARKER) != 1 or not prompt.endswith(SUFFIX):
        raise ValueError(f"{task_id}: unexpected prompt wrapper")
    cut = prompt.index(MARKER) + len(MARKER)
    prefix = prompt[:cut]
    visible = prompt[cut:len(prompt) - len(SUFFIX)]
    if prefix + visible + SUFFIX != prompt:
        raise ValueError(f"{task_id}: prompt segmentation is not lossless")
    return prefix, visible, SUFFIX


def record_footprints(ownership, number):
    """Character ranges each category's transformation is permitted to touch.

    For the whole-line categories this is the physical line block the historical
    builder deletes; for the pure-deletion categories it is the owned spans.
    """
    payload = ownership[number]
    if number == 1:
        return normalise([r["line_span"] for r in payload["records"]]
                         + payload["owned_spans"])
    if number == 2:
        return normalise([r["span"] for r in payload["records"]]
                         + payload["owned_spans"])
    if number in (3, 4, 5):
        return normalise([r["block_span"] for r in payload["records"]]
                         + payload["owned_spans"])
    return payload["owned_spans"]


def classify_edits(baseline, ownership, number):
    """Attribute every edit to owned ownership or to a declared operation."""
    payload = ownership[number]
    owned = payload["owned_spans"]
    footprint = record_footprints(ownership, number)

    classified = []
    unexplained = []

    for start, end, replacement in payload["edits"]:
        span = [(start, end)]
        pure_deletion = replacement == "" and not subtract(span, owned)

        if pure_deletion:
            kind = "owned_span_deletion"
        elif not subtract(span, footprint):
            kind = "declared_operation"
        else:
            kind = "unexplained"

        # Text may only be written back if it already existed inside the span,
        # with the single exception of category 01's structural `pass`.
        if replacement:
            original = baseline[start:end]
            residue = replacement
            for piece in (STRUCTURAL_PASS_TOKEN,) if number == 1 else ():
                residue = residue.replace(piece, "", 1)
            if not _is_subsequence_of_parts(residue, original):
                kind = "unexplained"

        record = {
            "span": [start, end],
            "replacement": replacement,
            "kind": kind,
            "chars_removed": (end - start) - len(replacement),
        }
        classified.append(record)
        if kind == "unexplained":
            unexplained.append(record)

    return classified, unexplained


def _is_subsequence_of_parts(residue, original):
    """Every character written back must come from the original span."""
    remaining = Counter(original)
    for character in residue:
        if remaining[character] <= 0:
            return False
        remaining[character] -= 1
    return True


def build_task_category(baseline_visible, prefix, suffix, ownership, number):
    ablated = transform(baseline_visible, ownership, number)
    classified, unexplained = classify_edits(baseline_visible, ownership, number)
    payload = ownership[number]

    changed = normalise([tuple(item["span"]) for item in classified])
    prompt = prefix + ablated + suffix

    return {
        "ablated_visible_code": ablated,
        "prompt": prompt,
        "edit_records": classified,
        "unexplained": unexplained,
        "metrics": {
            "ownership_span_count": payload["owned_span_count"],
            "owned_byte_count": payload["owned_byte_count"],
            "option_b_carveout_count": len(payload["option_b_carveouts"]),
            "bytes_before": len(baseline_visible),
            "bytes_after": len(ablated),
            "bytes_removed": len(baseline_visible) - len(ablated),
            "bytes_changed": sum(end - start for start, end in changed),
            "changed_byte_ranges": [list(span) for span in changed],
            "edit_count": len(classified),
            "declared_operation_count": sum(1 for c in classified
                                            if c["kind"] == "declared_operation"),
            "unexplained_changes": len(unexplained),
            "unexplained_changed_byte_ranges": [item["span"] for item in unexplained],
            "mask_count": ablated.count("[MASK]"),
            "ablated_visible_code_sha256": sha_text(ablated),
            "ablated_full_prompt_sha256": sha_text(prompt),
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true",
                        help="compute everything, write nothing")
    parser.add_argument("--limit", type=int, default=None,
                        help="process only the first N tasks (smoke test)")
    parser.add_argument("--force", action="store_true",
                        help="allow writing into an existing datasets/ tree")
    args = parser.parse_args()

    rows = [json.loads(l) for l in MANIFEST.read_text().splitlines() if l.strip()]
    if len(rows) != 309:
        raise SystemExit(f"expected 309 manifest rows, found {len(rows)}")
    if args.limit:
        rows = rows[:args.limit]

    if not args.dry_run and DATASETS.exists() and not args.force:
        raise SystemExit(f"refusing to overwrite an existing tree: {DATASETS}\n"
                         "nothing was written; pass --force only deliberately")

    frozen = {}
    for line in OWNERSHIP_SUMMARY.read_text().splitlines():
        if line.strip():
            entry = json.loads(line)
            frozen[(entry["task_id"], entry["category_number"])] = entry

    prompt_manifest = {}
    for line in KIT_PROMPT_MANIFEST.read_text().splitlines():
        if line.strip():
            entry = json.loads(line)
            prompt_manifest[entry["task_id"]] = entry

    build_records = []
    totals = Counter()
    per_category = {number: Counter() for number, _, _ in CATEGORIES}
    problems = []

    for row in rows:
        task_id = row["task_id"]
        prompt_path = KIT / "prompts" / task_id / PROMPT_FILENAME
        baseline_prompt = prompt_path.read_text(encoding="utf-8")
        prefix, baseline_visible, suffix = split_prompt(baseline_prompt, task_id)

        # Ownership is computed ONCE per task, from the baseline visible source.
        _, ownership = compute_ownership(baseline_visible)

        for number, name, variant in CATEGORIES:
            key = (task_id, number)
            if key in frozen:
                expected = frozen[key]
                if (expected["owned_span_count"] != ownership[number]["owned_span_count"]
                        or expected["owned_byte_count"]
                        != ownership[number]["owned_byte_count"]):
                    problems.append({"task_id": task_id, "category_number": number,
                                     "problem": "ownership differs from the frozen Stage 6 map"})

            built = build_task_category(baseline_visible, prefix, suffix, ownership, number)
            metrics = built["metrics"]

            if metrics["mask_count"] != 1:
                problems.append({"task_id": task_id, "category_number": number,
                                 "problem": f"mask_count={metrics['mask_count']}"})
            if metrics["unexplained_changes"]:
                problems.append({"task_id": task_id, "category_number": number,
                                 "problem": "unexplained changes",
                                 "ranges": metrics["unexplained_changed_byte_ranges"]})

            variant_dir = DATASETS / variant / task_id
            visible_path = variant_dir / VISIBLE_FILENAME
            out_prompt_path = variant_dir / PROMPT_FILENAME

            if not args.dry_run:
                write_verified(visible_path, built["ablated_visible_code"])
                written_prompt_sha = write_verified(out_prompt_path, built["prompt"])
                if written_prompt_sha != metrics["ablated_full_prompt_sha256"]:
                    problems.append({"task_id": task_id, "category_number": number,
                                     "problem": "written prompt hash mismatch"})

            per_category[number]["variants"] += 1
            per_category[number]["bytes_removed"] += metrics["bytes_removed"]
            per_category[number]["spans"] += metrics["ownership_span_count"]
            per_category[number]["unexplained"] += metrics["unexplained_changes"]
            if metrics["bytes_removed"] == 0:
                per_category[number]["zero_removal"] += 1
            totals["variants"] += 1

            build_records.append({
                "task_id": task_id,
                "problem_id": row["problem_id"],
                "ablation_variant": variant,
                "ablation_category_number": number,
                "ablation_category_removed": name,
                "ablation_dataset_size": len(rows),
                "source_manifest": str(MANIFEST),
                "original_prompt_path": str(prompt_path),
                "final_prompt_path": str(out_prompt_path),
                "baseline_visible_code_path": str(KIT / row["masked_path"]),
                "ablated_visible_code_path": str(visible_path),
                "baseline_full_prompt_sha256": sha_text(baseline_prompt),
                "baseline_prompt_prefix_sha256": sha_text(prefix),
                "baseline_visible_code_sha256": sha_text(baseline_visible),
                "baseline_prompt_suffix_sha256": sha_text(suffix),
                "prompt_version": prompt_manifest[task_id]["prompt_version"],
                **metrics,
                "task_program_executed_during_construction": False,
                "tests_executed_during_construction": False,
                "model_generation_executed_during_construction": False,
                "source_row": row,
            })

    LOGS.mkdir(parents=True, exist_ok=True)
    mode = "dryrun" if args.dry_run else "build"
    digest = None
    if not args.dry_run:
        digest = write_jsonl_verified(LOGS / "stage9_build_records.jsonl", build_records)

    print("=" * 78)
    print(f"FINAL-309 ABLATION BUILDER ({mode})")
    print("=" * 78)
    print(f"tasks              : {len(rows)}")
    print(f"categories         : {len(CATEGORIES)}")
    print(f"variants           : {totals['variants']} "
          f"(expected {len(rows) * len(CATEGORIES)})")
    print(f"output root        : {DATASETS}")
    print()
    print(f"{'cat':<4}{'name':<36}{'variants':>9}{'spans':>8}"
          f"{'bytes_rm':>10}{'zero_rm':>9}{'unexpl':>8}")
    for number, name, _ in CATEGORIES:
        stats = per_category[number]
        print(f"{number:02d}  {name:<36}{stats['variants']:>9}{stats['spans']:>8}"
              f"{stats['bytes_removed']:>10}{stats['zero_removal']:>9}"
              f"{stats['unexplained']:>8}")
    print()
    print(f"problems: {len(problems)}")
    for item in problems[:20]:
        print(f"  {item}")
    if digest:
        print(f"stage9_build_records.jsonl: {digest}")
    print("models executed: False | task programs executed: False | "
          "tests executed: False | evaluators executed: False")
    print("RESULT:", "PASS" if not problems else "FAIL")
    print("=" * 78)
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
