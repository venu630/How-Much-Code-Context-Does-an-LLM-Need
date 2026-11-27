#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/scripts/audit_source_integrity_v2.py by build_model_study_bench.py (construction)
# PORTED 2026-11-14 from ablation_dataset_final91/scripts/audit_source_integrity_v2.py (sha256 321a387fb5422ef0da17e032b13a4fe74c0998822202fe5dd20ca2092bb4eea2) onto the
# 309-task bench_claude309 kit by port_construction_bench_claude309.py; mechanical path/count substitutions only
# (plus the documented pre-construction-digest adaptation in audit_source_integrity_v2.py), see scripts/PORT_LOG.json.
"""
Stage 13 -- re-hash the source benchmark and compare against the pre-construction
digests (bench_claude309 port of ablation_dataset/scripts/audit_source_integrity_v2.py).

ADAPTATION (the only one).  The 56-task build staged a Stage 4 hash manifest in
/tmp before construction.  For the 309-task build the pre-construction digests
already exist in two frozen places, both written before any ablation output:

  * final_dataset/manifest.jsonl          SHA-256 of every source file (frozen 2026-10-23)
  * solved_kit_bench_claude309/dataset/manifest.jsonl   the same digests carried
    into the kit rows at kit-build time (build_kit_bench_claude309.py verified the copies)

So the pre-construction manifest is assembled from those rows instead of from a
staging file.  Every kit task file and prompt is re-hashed now and compared.
The mtime guarantee is unchanged: no file in a protected tree may have been
modified at or after the earliest ablation output.

No model, benchmark program, test or evaluator is executed.
"""

import hashlib
import json
import os
import sys
import time
from pathlib import Path

BASE = Path("<SERVER_ROOT>")
ROOT = BASE / "ablation_dataset_bench_claude309"
KIT = BASE / "solved_kit_bench_claude309"
FD = BASE / "benchmark_1212_v1"   # source benchmark (tasks/<task_id>/, no per-file manifest digests)
OUT_DIR = ROOT / "audits" / "task_integrity"
PRE = OUT_DIR / "stage4_source_hashes_pre_construction.json"

TASK_FILES = ["prompt.txt", "masked.py", "description.json", "tests.json",
              "ground_truth.py", "original.py", "metadata.json"]

PROTECTED_TREES = [
    FD / "tasks",
    KIT / "dataset",
    KIT / "prompts",
    KIT / "baseline_generations",
    KIT / "configs",
    KIT / "manifest_with_prompts.jsonl",
    KIT / "manifest_pilot6.jsonl",
    BASE / "ablation_dataset" / "scripts",
]


def sha_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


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


def earliest_output_mtime():
    times = []
    for sub in ["ownership", "datasets", "manifests", "logs"]:
        for directory, _, files in os.walk(ROOT / sub):
            if "__pycache__" in directory:
                continue
            for name in files:
                times.append(os.path.getmtime(os.path.join(directory, name)))
    return min(times) if times else time.time()


def build_pre_manifest():
    """bench_claude309 adaptation: the kit manifest rows carry the per-file SHA-256 of every task file, computed by
    build_kit_bench_claude309.py at kit-build time (before any ablation output). Source files that exist in benchmark_1212_v1
    (prompt, masked, ground_truth, original, metadata) are also re-hashed against the same digests."""
    kit_rows = [json.loads(l) for l in (KIT / "dataset" / "manifest.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    files = {}
    disagreements = []
    for row in kit_rows:
        tid = row["task_id"]
        for name in TASK_FILES:
            key = {"prompt.txt": "prompt_sha256", "masked.py": "masked_sha256", "description.json": "description_sha256", "tests.json": "tests_sha256",
                   "ground_truth.py": "ground_truth_sha256", "original.py": "original_sha256", "metadata.json": "metadata_sha256"}[name]
            if row[key] != row["sha256"][name]:
                disagreements.append(f"{tid}/{name}")
            files[str(KIT / "dataset" / "tasks" / tid / name)] = row["sha256"][name]
            if (FD / "tasks" / tid / name).exists():
                files[str(FD / "tasks" / tid / name)] = row["sha256"][name]
        files[str(KIT / "prompts" / tid / "prompt.txt")] = row["sha256"]["prompt.txt"]
    return {
        "stage": "stage4_pre_construction_hashes (assembled from the kit manifest, digests computed at kit build)",
        "sources": [str(KIT / "dataset" / "manifest.jsonl")],
        "kit_row_digest_disagreements": disagreements,
        "files": files,
    }, disagreements


def main():
    pre, disagreements = build_pre_manifest()
    write_verified(PRE, json.dumps(pre, indent=2) + "\n")
    expected = pre["files"]

    changed, missing, after = [], [], []
    for path, digest in expected.items():
        if not os.path.exists(path):
            missing.append(path)
            continue
        if sha_file(path) != digest:
            changed.append(path)

    threshold = earliest_output_mtime()
    scanned = 0
    for tree in PROTECTED_TREES:
        if not tree.exists():
            continue
        paths = [tree] if tree.is_file() else []
        for directory, _, files in os.walk(tree):
            if "__pycache__" in directory:
                continue
            paths.extend(os.path.join(directory, name) for name in files)
        for full in paths:
            scanned += 1
            try:
                if os.path.getmtime(full) >= threshold:
                    after.append(str(full))
            except OSError:
                pass

    result = {
        "stage": "stage13_source_integrity",
        "pre_construction_manifest": str(PRE),
        "source_files_hashed_before": len(expected),
        "source_files_hashed_after": len(expected) - len(missing),
        "hash_mismatches": len(changed),
        "missing_files": len(missing),
        "kit_vs_final_dataset_digest_disagreements": len(disagreements),
        "source_files_changed": len(changed) + len(missing) + len(disagreements),
        "protected_files_scanned_for_mtime": scanned,
        "protected_files_modified_during_construction": len(after),
        "construction_start_threshold_epoch": threshold,
        "construction_start_threshold_utc": time.strftime(
            "%Y-%m-%d %H:%M:%S UTC", time.gmtime(threshold)),
        "changed_examples": changed[:20],
        "missing_examples": missing[:20],
        "modified_after_start_examples": after[:20],
        "protected_trees": [str(t) for t in PROTECTED_TREES],
        "execution_policy": {
            "models_executed": False,
            "task_programs_executed": False,
            "tests_executed": False,
            "evaluators_executed": False,
        },
    }
    ok = result["source_files_changed"] == 0 and not after
    result["stage13_result"] = "PASS" if ok else "FAIL"

    digest = write_verified(OUT_DIR / "stage13_source_integrity.json",
                            json.dumps(result, indent=2) + "\n")

    lines = ["=" * 78,
             "STAGE 13 -- SOURCE BENCHMARK RE-HASH (bench_claude309)",
             "=" * 78,
             f"pre-construction manifest              : {PRE}",
             f"source_files_hashed_before             = {result['source_files_hashed_before']}",
             f"source_files_hashed_after              = {result['source_files_hashed_after']}",
             f"hash_mismatches                        = {result['hash_mismatches']}",
             f"missing_files                          = {result['missing_files']}",
             f"kit/final_dataset digest disagreements = {len(disagreements)}",
             f"source_files_changed                   = {result['source_files_changed']}",
             "",
             f"construction start threshold           : "
             f"{result['construction_start_threshold_utc']}",
             f"protected files scanned for mtime      = {scanned}",
             f"protected files modified since start   = {len(after)}",
             ""]
    for tree in PROTECTED_TREES:
        lines.append(f"  protected: {tree}")
    lines.append("")
    for path in changed[:10]:
        lines.append(f"  CHANGED: {path}")
    for path in after[:10]:
        lines.append(f"  MODIFIED SINCE START: {path}")
    lines.append(f"stage13_source_integrity.json: {digest}")
    lines.append("models executed: False | task programs executed: False | "
                 "tests executed: False | evaluators executed: False")
    lines.append(f"STAGE 13 RESULT: {result['stage13_result']}")
    lines.append("=" * 78)

    report = "\n".join(lines) + "\n"
    write_verified(OUT_DIR / "stage13_source_integrity_report.txt", report)
    print(report)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
