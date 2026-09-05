#!/usr/bin/env python3
"""
STAGE 0 -- environment and source audit for qwen_random_pair20.

NEW script. Nothing is copied or adapted from a frozen source, so there is no
source SHA-256 lineage to record for this file itself. It only READS the four
read-only source trees and writes into the new experiment root.

It records, for every artifact this experiment will depend on, the exact path
and its current on-disk SHA-256, and cross-checks each one against the hash
recorded by the previous experiment's Stage 0 provenance
(qwen_combination_error_calibration/source_provenance/stage0_source_provenance_v1.json)
so that "0 historical source files modified" is an evidenced claim, not an
assertion.
"""
import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
NEW = ROOT / "qwen_random_pair20"
PREV_PROV = ROOT / "qwen_combination_error_calibration/source_provenance/stage0_source_provenance_v1.json"

SUBDIRS = [
    "configs", "source_provenance", "manifests", "sampled_pairs", "datasets",
    "prompts", "raw_outputs", "evaluated_outputs", "token_counts", "analysis",
    "audits", "scripts", "reports", "logs",
]


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_tree(d: Path) -> tuple[str, int]:
    """sha256 over the 'relpath:filehash' listing.

    The traversal is os.walk with dirs and files sorted at each level -- the
    exact convention used by
    qwen_combination_error_calibration/scripts/stage0_audit_sources_v1.py
    (dir_digest, lines 86-95). It is deliberately NOT a global lexicographic
    sort of relative paths: os.walk emits a directory's own files before
    descending, which orders `generation_runs.jsonl` ahead of `01_.../` where a
    global sort would not. The two orderings hash the same file multiset to
    different digests, so matching the frozen convention is what makes the
    cross-check against the previous experiment meaningful.
    """
    entries = []
    for root, dirs, files in os.walk(d):
        dirs.sort()
        for name in sorted(files):
            fp = Path(root) / name
            entries.append("%s:%s" % (fp.relative_to(d), sha256_file(fp)))
    blob = "\n".join(entries).encode()
    return hashlib.sha256(blob).hexdigest(), len(entries)


# item_id, description, path, kind
ITEMS = [
    ("01", "56-task common-solved source manifest",
     "common_solved_kit/dataset/manifest.jsonl", "file"),
    ("01b", "56-task dataset provenance",
     "common_solved_kit/dataset/provenance.json", "file"),
    ("02", "56-task task directories (original/masked/ground_truth/tests/description/metadata)",
     "common_solved_kit/dataset/tasks", "dir"),
    ("02b", "56-task model-facing baseline prompts",
     "common_solved_kit/prompts", "dir"),
    ("02c", "56-task manifest with prompts",
     "common_solved_kit/manifest_with_prompts.jsonl", "file"),
    ("03", "final 11 single-category ablation datasets",
     "ablation_dataset/datasets", "dir"),
    ("03b", "final 11 single-category ablation manifests",
     "ablation_dataset/manifests", "dir"),
    ("03c", "ablation manifest index (canonical task order)",
     "ablation_dataset/manifest_index.json", "file"),
    ("03d", "frozen baseline ownership spans (edit plan source)",
     "ablation_dataset/ownership/baseline_ownership.jsonl", "file"),
    ("03e", "frozen ownership per-variant summary",
     "ablation_dataset/ownership/baseline_ownership_summary.jsonl", "file"),
    ("03f", "Option B carve-outs",
     "ablation_dataset/ownership/option_b_carveouts.jsonl", "file"),
    ("03g", "ownership/transform implementation (FINAL, frozen)",
     "ablation_dataset/scripts/final56_ownership_v2.py", "file"),
    ("03h", "single-category dataset builder (FINAL, frozen)",
     "ablation_dataset/scripts/build_final56_ablation_datasets_v2.py", "file"),
    ("04", "11 single-category Qwen results (long, per task x category)",
     "ablation_dataset/rq1_final56_ablation_execution_v1/results/ablation_results_long.csv", "file"),
    ("04b", "11 single-category Qwen results (per-category summary)",
     "ablation_dataset/rq1_final56_ablation_execution_v1/results/category_accuracy_summary.csv", "file"),
    ("04c", "cross-model category error summary",
     "ablation_dataset/rq1_final56_ablation_execution_v1/results/category_error_summary.csv", "file"),
    ("04d", "Qwen single-category raw generations",
     "ablation_dataset/rq1_final56_ablation_execution_v1/generation/qwen", "dir"),
    ("05b", "baseline Qwen frozen generations (pipeline check source)",
     "common_solved_kit/baseline_generations/qwen", "dir"),
    ("06", "Qwen model configuration (single-category ablation execution, FINAL)",
     "ablation_dataset/rq1_final56_ablation_execution_v1/configs/qwen_final56_ablation.json", "file"),
    ("06b", "Qwen baseline model configuration",
     "common_solved_kit/configs/qwen.json", "file"),
    ("07b", "shared generation driver (FINAL)",
     "ablation_dataset/rq1_final56_ablation_execution_v1/scripts/generate_common_v1.py", "file"),
    ("07c", "frozen kit Qwen generator (verbatim request fn)",
     "common_solved_kit/scripts/generate_qwen.py", "file"),
    ("07d", "ablation run-row kit (evaluation-target rule; imported by pair_kit_v1)",
     "ablation_dataset/rq1_final56_ablation_execution_v1/scripts/ablation_kit_v1.py", "file"),
    ("07e", "frozen kit common module",
     "common_solved_kit/scripts/common_kit.py", "file"),
    ("08", "unified extractor / post-processing",
     "common_solved_kit/scripts/58a_extract_unified_final454.py", "file"),
    ("09b", "frozen kit evaluator (process_one, authoritative)",
     "common_solved_kit/scripts/evaluate_kit.py", "file"),
    ("10", "Qwen code-token results (per task x category)",
     "ablation_dataset/token_counts_v1/results/ablation_token_counts_long.csv", "file"),
    ("10b", "Qwen code-token category summary",
     "ablation_dataset/token_counts_v1/results/category_token_summary.csv", "file"),
    ("10c", "Qwen tokenizer configuration (identifier + pinned revision)",
     "ablation_dataset/token_counts_v1/configs/qwen_tokenizer.json", "file"),
    ("10d", "token counting implementation",
     "ablation_dataset/token_counts_v1/scripts/count_final56_ablation_tokens_v1.py", "file"),
    ("10e", "baseline 56-program token counter (tokenizer origin)",
     "common_solved_kit/scripts/count_tokens_56_programs.py", "file"),
    # --- multi-category infrastructure from the previous experiment ---
    ("20", "combination ownership/composition engine (multi-category, validated)",
     "qwen_combination_error_calibration/scripts/combination_ownership_v1.py", "file"),
    ("20b", "combination shared kit (run rows, evaluation-target rule)",
     "qwen_combination_error_calibration/scripts/combination_kit_v1.py", "file"),
    ("20c", "combination dataset builder",
     "qwen_combination_error_calibration/scripts/stage5_build_combination_datasets_v1.py", "file"),
    ("20d", "combination Qwen generator",
     "qwen_combination_error_calibration/scripts/generate_qwen_combination_v1.py", "file"),
    ("20e", "combination offline evaluator",
     "qwen_combination_error_calibration/scripts/evaluate_combination_v1.py", "file"),
    ("20f", "combination token baseline audit (54976 vs 54924 resolution)",
     "qwen_combination_error_calibration/audits/stage5_token_baseline_audit_v1.json", "file"),
    ("20g", "combination composition feasibility probe (671 collisions classified)",
     "qwen_combination_error_calibration/audits/stage0_composition_feasibility_v1.json", "file"),
    ("20h", "previous experiment Stage 0 provenance (hash cross-check source)",
     "qwen_combination_error_calibration/source_provenance/stage0_source_provenance_v1.json", "file"),
]


def main():
    # ---- new output root status -------------------------------------------
    root_status = {
        "path": str(NEW),
        "existed_before_this_stage": NEW.exists(),
        "pre_existing_entries": sorted(p.name for p in NEW.iterdir()) if NEW.exists() else [],
    }
    if NEW.exists() and any(NEW.iterdir()):
        # Only a skeleton created by this same script is acceptable.
        unexpected = [p.name for p in NEW.iterdir() if p.name not in SUBDIRS]
        if unexpected:
            print("STOP: %s already exists and contains: %s" % (NEW, unexpected))
            sys.exit(2)

    NEW.mkdir(parents=True, exist_ok=True)
    for s in SUBDIRS:
        (NEW / s).mkdir(exist_ok=True)

    # ---- previous provenance for cross-check ------------------------------
    prev = {}
    if PREV_PROV.exists():
        for it in json.load(PREV_PROV.open()).get("items", []):
            if it.get("exact_path"):
                prev[it["exact_path"]] = it.get("version_or_hash")

    records = []
    missing = 0
    changed = 0
    for item_id, desc, rel, kind in ITEMS:
        p = ROOT / rel
        rec = {
            "item": item_id,
            "description": desc,
            "exact_path": str(p),
            "kind": kind,
        }
        if not p.exists():
            rec.update(status="MISSING", sha256="", size_or_count="")
            missing += 1
        elif kind == "file":
            rec.update(status="OK", sha256=sha256_file(p), size_or_count=str(p.stat().st_size))
        else:
            h, n = sha256_tree(p)
            rec.update(status="OK", sha256=h, size_or_count="%d files" % n)
        # cross-check against the previous experiment's recorded hash
        old = prev.get(str(p))
        if old:
            rec["prev_experiment_sha256"] = old
            if old == rec["sha256"]:
                rec["unchanged_since_prev_experiment"] = True
            else:
                rec["unchanged_since_prev_experiment"] = False
                changed += 1
        else:
            rec["prev_experiment_sha256"] = ""
            rec["unchanged_since_prev_experiment"] = None
        records.append(rec)

    # ---- served model preflight (read-only /api/tags) ----------------------
    import urllib.request
    try:
        with urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=20) as r:
            tags = json.load(r)
        served = [
            {
                "name": m["name"],
                "size_bytes": m.get("size"),
                "quantization_level": (m.get("details") or {}).get("quantization_level"),
                "digest": m.get("digest", "")[:16],
            }
            for m in tags.get("models", [])
        ]
    except Exception as exc:  # pragma: no cover
        served = [{"error": repr(exc)}]

    out = {
        "experiment": "qwen_random_pair20",
        "stage": "STAGE 0 -- environment and source audit",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "host": os.uname().nodename,
        "python": sys.version.split()[0],
        "read_only_sources": [
            str(ROOT / "ablation_dataset"),
            str(ROOT / "common_solved_kit"),
            str(ROOT / "dataset"),
            str(ROOT / "qwen_combination_error_calibration"),
        ],
        "write_root": str(NEW),
        "new_output_root_status": root_status,
        "created_subdirectories": SUBDIRS,
        "served_ollama_models": served,
        "cross_check_vs_previous_experiment": {
            "source": str(PREV_PROV),
            "items_with_prior_hash": sum(1 for r in records if r["prev_experiment_sha256"]),
            "items_changed_since": changed,
            "items_missing": missing,
        },
        "items": records,
    }

    op = NEW / "source_provenance/stage0_source_provenance_v1.json"
    op.write_text(json.dumps(out, indent=2) + "\n")

    import csv
    cp = NEW / "source_provenance/stage0_source_provenance_v1.csv"
    with cp.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=[
            "item", "description", "exact_path", "kind", "status", "sha256",
            "size_or_count", "prev_experiment_sha256", "unchanged_since_prev_experiment"])
        w.writeheader()
        w.writerows(records)

    print("items audited      : %d" % len(records))
    print("missing            : %d" % missing)
    print("changed vs previous: %d" % changed)
    print("with prior hash    : %d" % out["cross_check_vs_previous_experiment"]["items_with_prior_hash"])
    print("wrote %s" % op)
    print("wrote %s" % cp)


if __name__ == "__main__":
    main()
