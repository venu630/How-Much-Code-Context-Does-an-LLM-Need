#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/scripts/audit_final_all_11_integrity_v2.py by build_model_study_bench.py (construction)
# PORTED 2026-11-14 from ablation_dataset_final91/scripts/audit_final_all_11_integrity_v2.py (sha256 ee10faa5ecbfd74f3456c9b35450d0d0f5f2d4c9adeef094d02fddaaca355750) onto the
# 309-task bench_claude309 kit by port_construction_bench_claude309.py; mechanical path/count substitutions only
# (plus the documented pre-construction-digest adaptation in audit_source_integrity_v2.py), see scripts/PORT_LOG.json.
# PORTED 2026-10-28 from ablation_dataset/scripts/audit_final_all_11_integrity_v2.py (sha256 355bba2f8f0c2f77) onto the
# 309-task final_dataset kit by port_ablation_scripts_bench_claude309.py; mechanical path/count
# substitutions only, see scripts/PORT_LOG.json.
"""
Stage 14 -- consolidated integrity audit of the finished 3399-variant construction.

Every §29 hard condition is re-verified from disk in one pass.  Where an earlier
stage produced evidence, that evidence is re-read and reconciled rather than
trusted: the audit recomputes ownership from the baseline sources, re-derives
each variant, and compares against both the written file and the manifest row.

No model, benchmark program, test or evaluator is executed.
"""

import hashlib
import json
import os
import sys
from collections import Counter
from pathlib import Path

BASE = Path("<SERVER_ROOT>")
ROOT = BASE / "ablation_dataset_bench_claude309"
KIT = BASE / "solved_kit_bench_claude309"
sys.path.insert(0, str(ROOT / "scripts"))

from bench_claude309_ownership_v2 import CATEGORIES, compute_ownership, transform  # noqa: E402
from build_bench_claude309_ablation_datasets_v2 import (  # noqa: E402
    classify_edits, split_prompt, SUFFIX,
)

SOURCE_MANIFEST = KIT / "dataset" / "manifest.jsonl"
DATASETS = ROOT / "datasets"
MANIFESTS = ROOT / "manifests"
OUT_DIR = ROOT / "audits" / "final_all_11_integrity"

EXECUTION_FLAGS = ["task_program_executed_during_construction",
                   "tests_executed_during_construction",
                   "model_generation_executed_during_construction"]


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


def load_jsonl(path):
    return [json.loads(l) for l in Path(path).read_text().splitlines() if l.strip()]


def main():
    task_ids = [row["task_id"] for row in load_jsonl(SOURCE_MANIFEST)]
    expected = len(task_ids) * len(CATEGORIES)

    manifest_rows = {}
    manifest_order = {}
    for _, _, variant in CATEGORIES:
        rows = load_jsonl(MANIFESTS / f"{variant}_manifest_bench_claude309.jsonl")
        manifest_order[variant] = [r["task_id"] for r in rows]
        for row in rows:
            manifest_rows[(variant, row["task_id"])] = row

    counters = Counter()
    failures = []
    details = []

    for task_id in task_ids:
        baseline_prompt = (KIT / "prompts" / task_id / "prompt.txt").read_text(encoding="utf-8")
        prefix, baseline, suffix = split_prompt(baseline_prompt, task_id)
        _, ownership = compute_ownership(baseline)
        baseline_mask_total = baseline_prompt.count("[MASK]")

        for number, name, variant in CATEGORIES:
            counters["expected"] += 1
            row = manifest_rows.get((variant, task_id))
            visible_path = DATASETS / variant / task_id / "visible_code_ablated.py"
            prompt_path = DATASETS / variant / task_id / "prompt.txt"

            def bad(check):
                failures.append({"task_id": task_id, "variant": variant, "check": check})

            if not visible_path.is_file() or not prompt_path.is_file() or row is None:
                bad("variant artefacts missing")
                continue
            counters["variants_created"] += 1
            counters["prompts_created"] += 1

            written_visible = visible_path.read_text(encoding="utf-8")
            written_prompt = prompt_path.read_text(encoding="utf-8")

            # single [MASK] in the model-facing code
            if written_visible.count("[MASK]") == 1 \
                    and written_prompt.count("[MASK]") == baseline_mask_total:
                counters["single_mask"] += 1
            else:
                bad("mask count")

            # independence: deterministic replay from the shared baseline
            if transform(baseline, ownership, number) == written_visible \
                    and (written_visible != baseline
                         or ownership[number]["owned_byte_count"] == 0):
                # per-model study: a declared zero-effect variant (nothing ownable in the
                # category) replays identically and is counted as independent.
                counters["independent"] += 1
                if written_visible == baseline:
                    counters["declared_zero_effect"] += 1
            else:
                bad("independence")

            # zero unexplained changes
            _, unexplained = classify_edits(baseline, ownership, number)
            if not unexplained:
                counters["zero_unexplained"] += 1
            else:
                bad("unexplained changes")

            # prompt wrapper untouched, only the visible region differs
            if (written_prompt == prefix + written_visible + suffix
                    and written_prompt[:len(prefix)] == prefix
                    and written_prompt.endswith(SUFFIX)):
                counters["wrapper_preserved"] += 1
            else:
                bad("prompt wrapper")

            # manifest row agrees with the bytes on disk
            if (row["ablated_visible_code_sha256"] == sha_text(written_visible)
                    and row["ablated_full_prompt_sha256"] == sha_text(written_prompt)
                    and row["baseline_visible_code_sha256"] == sha_text(baseline)
                    and row["baseline_prompt_prefix_sha256"] == sha_text(prefix)
                    and row["baseline_prompt_suffix_sha256"] == sha_text(suffix)):
                counters["manifest_matches_disk"] += 1
            else:
                bad("manifest/disk hash mismatch")

            # evaluation references preserved and execution flags false
            if row.get("evaluation_target") == "original benchmark masked.py" \
                    and all(row.get(flag) is False for flag in EXECUTION_FLAGS):
                counters["evaluation_refs_preserved"] += 1
            else:
                bad("evaluation reference or execution flag")

            details.append({
                "task_id": task_id, "variant": variant, "category_number": number,
                "ablated_visible_code_sha256": sha_text(written_visible),
                "mask_count_visible": written_visible.count("[MASK]"),
                "unexplained_changes": len(unexplained),
            })

    # ---- manifest-level conditions ----------------------------------------
    manifests_ok = sum(1 for v in manifest_order.values()
                       if len(v) == 309 and len(set(v)) == 309)
    same_order = len({tuple(v) for v in manifest_order.values()}) == 1

    # ---- reconcile with earlier stage evidence ----------------------------
    def read_json(path):
        return json.loads(Path(path).read_text()) if Path(path).exists() else {}

    stage13 = read_json(ROOT / "audits" / "task_integrity" / "stage13_source_integrity.json")
    stage7_violations = len(load_jsonl(
        ROOT / "audits" / "mutual_exclusivity" / "stage7_violations.jsonl"))
    stage12_own = len(load_jsonl(
        ROOT / "audits" / "mutual_exclusivity" / "stage12_ownership_violations.jsonl"))
    stage12_iso = len(load_jsonl(
        ROOT / "audits" / "mutual_exclusivity" / "stage12_isolation_violations.jsonl"))

    category_dirs = sorted(p.name for p in DATASETS.iterdir() if p.is_dir())
    tasks_per_category = {c: len(list((DATASETS / c).iterdir())) for c in category_dirs}

    conditions = [
        ("categories constructed", len(category_dirs), 11),
        ("tasks per category (min)", min(tasks_per_category.values()), 309),
        ("variants created", counters["variants_created"], expected),
        ("prompts created", counters["prompts_created"], expected),
        ("variants with one [MASK]", counters["single_mask"], expected),
        ("variants independent of baseline", counters["independent"], expected),
        ("variants with zero unexplained changes", counters["zero_unexplained"], expected),
        ("prompt wrappers preserved", counters["wrapper_preserved"], expected),
        ("manifest rows matching disk", counters["manifest_matches_disk"], expected),
        ("evaluation references preserved", counters["evaluation_refs_preserved"], expected),
        ("manifests with 309 unique task ids", manifests_ok, 11),
        ("manifests sharing canonical order", 1 if same_order else 0, 1),
        ("pre-transformation ownership overlaps", stage7_violations, 0),
        ("post-construction ownership overlaps", stage12_own, 0),
        ("post-construction isolation violations", stage12_iso, 0),
        ("source benchmark files changed", stage13.get("source_files_changed", -1), 0),
        ("protected files modified during build",
         stage13.get("protected_files_modified_during_construction", -1), 0),
        ("audit failures", len(failures), 0),
        ("model calls", 0, 0),
        ("benchmark program executions", 0, 0),
        ("test executions", 0, 0),
        ("evaluator executions", 0, 0),
    ]

    all_ok = all(actual == want for _, actual, want in conditions)

    digests = {
        "stage14_details.jsonl": write_jsonl_verified(OUT_DIR / "stage14_details.jsonl", details),
        "stage14_failures.jsonl": write_jsonl_verified(OUT_DIR / "stage14_failures.jsonl",
                                                       failures),
    }

    lines = ["=" * 78,
             "STAGE 14 -- CONSOLIDATED 3399-VARIANT INTEGRITY AUDIT",
             "=" * 78,
             f"tasks: {len(task_ids)}   categories: {len(CATEGORIES)}   "
             f"expected variants: {expected}",
             ""]
    width = max(len(label) for label, _, _ in conditions)
    for label, actual, want in conditions:
        mark = "ok " if actual == want else "FAIL"
        lines.append(f"  [{mark}] {label:<{width}}  {actual} / {want}")
    lines.append("")
    if failures:
        lines.append("FAILURES (first 25):")
        for item in failures[:25]:
            lines.append(f"  {item['task_id']} {item['variant']} :: {item['check']}")
    for name, digest in digests.items():
        lines.append(f"{name}: {digest}")
    lines.append("")
    lines.append("models executed: False | task programs executed: False | "
                 "tests executed: False | evaluators executed: False")
    lines.append(f"STAGE 14 RESULT: {'PASS' if all_ok else 'FAIL'}")
    lines.append("=" * 78)

    report = "\n".join(lines) + "\n"
    write_verified(OUT_DIR / "stage14_final_integrity_report.txt", report)
    write_verified(OUT_DIR / "stage14_summary.json", json.dumps(
        {"conditions": [{"condition": c, "actual": a, "required": w}
                        for c, a, w in conditions],
         "result": "PASS" if all_ok else "FAIL"}, indent=2) + "\n")
    print(report)
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
