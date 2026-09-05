#!/usr/bin/env python3
"""
Stage 13 -- re-hash the source benchmark and compare against Stage 4.

Two independent guarantees:

  1. Content.  Every file hashed before construction is re-hashed and compared.
     Required: source files changed = 0.

  2. Time.  No file anywhere in the source benchmark, the kit or the historical
     old_dataset_198 tree may have been modified at or after the moment this
     construction began.  The threshold is derived from the earliest mtime of
     the construction's own output, so it needs no hard-coded timestamp.

Also relocates the Stage 4 pre-construction hash manifest from its staging
location into the audit tree.

No model, benchmark program, test or evaluator is executed.
"""

import hashlib
import json
import os
import sys
import time
from pathlib import Path

BASE = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
ROOT = BASE / "ablation_dataset"
STAGING = Path("/tmp/stage4_source_hashes_final56.json")
OUT_DIR = ROOT / "audits" / "task_integrity"
PRE = OUT_DIR / "stage4_source_hashes_pre_construction.json"

PROTECTED_TREES = [
    BASE / "dataset" / "data" / "final_benchmark" / "common_solved_all4",
    BASE / "dataset" / "experiments" / "final454_prompts",
    BASE / "dataset" / "scripts",
    BASE / "common_solved_kit",
    BASE / "old_dataset_198" / "scripts",
    BASE / "old_dataset_198" / "experiments" / "rq1_category_ablation_v1",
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
    for directory, _, files in os.walk(ROOT):
        if "__pycache__" in directory:
            continue
        for name in files:
            times.append(os.path.getmtime(os.path.join(directory, name)))
    return min(times) if times else time.time()


def main():
    if not PRE.exists():
        if not STAGING.exists():
            raise SystemExit(f"pre-construction hash manifest not found: {STAGING}")
        write_verified(PRE, STAGING.read_text(encoding="utf-8"))

    pre = json.loads(PRE.read_text(encoding="utf-8"))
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
        for directory, _, files in os.walk(tree):
            if "__pycache__" in directory:
                continue
            for name in files:
                full = os.path.join(directory, name)
                scanned += 1
                try:
                    if os.path.getmtime(full) >= threshold:
                        after.append(full)
                except OSError:
                    pass

    result = {
        "stage": "stage13_source_integrity",
        "pre_construction_manifest": str(PRE),
        "source_files_hashed_before": len(expected),
        "source_files_hashed_after": len(expected) - len(missing),
        "hash_mismatches": len(changed),
        "missing_files": len(missing),
        "source_files_changed": len(changed) + len(missing),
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
             "STAGE 13 -- SOURCE BENCHMARK RE-HASH",
             "=" * 78,
             f"pre-construction manifest              : {PRE}",
             f"source_files_hashed_before             = {result['source_files_hashed_before']}",
             f"source_files_hashed_after              = {result['source_files_hashed_after']}",
             f"hash_mismatches                        = {result['hash_mismatches']}",
             f"missing_files                          = {result['missing_files']}",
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
