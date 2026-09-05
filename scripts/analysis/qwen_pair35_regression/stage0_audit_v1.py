#!/usr/bin/env python3
"""
STAGE 0 -- audit existing artifacts for qwen_pair35_regression.

NEW script. Read-only with respect to all five source trees; it creates only
the new experiment skeleton and its own provenance records.

It hashes every artifact this experiment will depend on and, where the artifact
also appears in the qwen_random_pair20 provenance record, cross-checks the
digest so that "0 historical files modified" is evidenced rather than asserted.
"""
import csv
import hashlib
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
KIT = DA / "common_solved_kit"
AB = DA / "ablation_dataset"
P20 = DA / "qwen_random_pair20"
NEW = DA / "qwen_pair35_regression"

SUBDIRS = ["configs", "manifests", "datasets", "prompts", "raw_outputs",
           "evaluated_outputs", "regression", "predictions", "analysis",
           "scripts", "audits", "reports", "logs"]

P20_PROV = P20 / "source_provenance/stage0_source_provenance_v1.json"

# item, description, path, kind
ITEMS = [
    ("01", "56-task common-solved source manifest",
     KIT / "dataset/manifest.jsonl", "file"),
    ("02", "56-task task root (original/masked/ground_truth/tests/description/metadata)",
     KIT / "dataset/tasks", "dir"),
    ("02b", "56-task model-facing baseline prompts",
     KIT / "prompts", "dir"),
    ("03", "single-category Qwen errors (released per-category summary)",
     AB / "rq1_final56_ablation_execution_v1/results/category_accuracy_summary.csv", "file"),
    ("03b", "single-category Qwen errors (released per-task long results)",
     AB / "rq1_final56_ablation_execution_v1/results/ablation_results_long.csv", "file"),
    ("03c", "single-category Qwen errors recovered by the 20% experiment",
     P20 / "source_provenance/qwen_atomic_errors.csv", "file"),
    ("04", "previous all-55-pair manifest",
     P20 / "manifests/all_55_pairs.csv", "file"),
    ("04b", "previous all-55-pair manifest metadata",
     P20 / "manifests/all_55_pairs_metadata.json", "file"),
    ("05", "previous random 11-pair manifest",
     P20 / "manifests/random_11_pairs_seed42.csv", "file"),
    ("05b", "previous 11-pair sampling config",
     P20 / "configs/pair_sampling_config.json", "file"),
    ("06", "previous 11 ACTUAL pair errors",
     P20 / "analysis/qwen_random_11_pairs_results.csv", "file"),
    ("06b", "previous 11-pair task-level evaluation results",
     P20 / "evaluated_outputs/qwen_pair_evaluation_long_v1.csv", "file"),
    ("07", "frozen ownership/transform implementation",
     AB / "scripts/final56_ownership_v2.py", "file"),
    ("07b", "pair composition engine (byte-identical validated copy)",
     P20 / "scripts/pair_ownership_v1.py", "file"),
    ("07c", "pair run-row kit",
     P20 / "scripts/pair_kit_v1.py", "file"),
    ("07d", "pair dataset builder",
     P20 / "scripts/stage4_build_pair_datasets_v1.py", "file"),
    ("08", "Qwen generator (pair experiment)",
     P20 / "scripts/generate_qwen_pair_v1.py", "file"),
    ("08b", "frozen kit Qwen generator (verbatim request fn)",
     KIT / "scripts/generate_qwen.py", "file"),
    ("09", "Qwen completion extractor (unified)",
     KIT / "scripts/58a_extract_unified_final454.py", "file"),
    ("10", "Qwen offline evaluator (frozen kit process_one)",
     KIT / "scripts/evaluate_kit.py", "file"),
    ("10b", "pair offline evaluator driver",
     P20 / "scripts/evaluate_pair_v1.py", "file"),
    ("11", "Qwen experiment configuration (pair experiment)",
     P20 / "configs/qwen_pair_experiment_v1.json", "file"),
    ("12", "ablation run-row kit (evaluation-target rule)",
     AB / "rq1_final56_ablation_execution_v1/scripts/ablation_kit_v1.py", "file"),
]


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_tree(d: Path):
    """os.walk with dirs/files sorted per level -- the convention used by the
    earlier experiments' provenance records, so digests are comparable."""
    entries = []
    for root, dirs, files in os.walk(d):
        dirs.sort()
        for name in sorted(files):
            fp = Path(root) / name
            entries.append("%s:%s" % (fp.relative_to(d), sha256_file(fp)))
    return hashlib.sha256("\n".join(entries).encode()).hexdigest(), len(entries)


def main():
    problems = []

    # ---- new root status ---------------------------------------------------
    pre_existing = sorted(p.name for p in NEW.iterdir()) if NEW.exists() else []
    unexpected = [n for n in pre_existing if n not in SUBDIRS]
    if unexpected:
        print("STOP: %s already exists and contains: %s" % (NEW, unexpected))
        return 2
    NEW.mkdir(parents=True, exist_ok=True)
    for s in SUBDIRS:
        (NEW / s).mkdir(exist_ok=True)

    # ---- prior provenance for cross-check ---------------------------------
    prior = {}
    if P20_PROV.exists():
        for it in json.load(P20_PROV.open()).get("items", []):
            if it.get("exact_path"):
                prior[it["exact_path"]] = it.get("sha256")

    records, missing, changed = [], 0, 0
    for item, desc, p, kind in ITEMS:
        rec = {"item": item, "description": desc, "exact_path": str(p), "kind": kind}
        if not p.exists():
            rec.update(status="MISSING", sha256="", size_or_count="")
            missing += 1
            problems.append("MISSING: %s" % p)
        elif kind == "file":
            rec.update(status="OK", sha256=sha256_file(p), size_or_count=str(p.stat().st_size))
        else:
            h, n = sha256_tree(p)
            rec.update(status="OK", sha256=h, size_or_count="%d files" % n)
        old = prior.get(str(p))
        rec["prior_experiment_sha256"] = old or ""
        if old:
            rec["unchanged_since_prior_experiment"] = (old == rec["sha256"])
            if old != rec["sha256"]:
                changed += 1
                problems.append("CHANGED since qwen_random_pair20: %s" % p)
        else:
            rec["unchanged_since_prior_experiment"] = None
        records.append(rec)

    # ---- counts that must hold --------------------------------------------
    man = [json.loads(l) for l in (KIT / "dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
    task_ids = {r["task_id"] for r in man}
    if len(man) != 56 or len(task_ids) != 56:
        problems.append("benchmark is %d rows / %d unique task_id, expected 56/56"
                        % (len(man), len(task_ids)))

    p55 = list(csv.DictReader((P20 / "manifests/all_55_pairs.csv").open()))
    if len(p55) != 55:
        problems.append("previous all-55 manifest has %d rows" % len(p55))

    prev11 = list(csv.DictReader((P20 / "analysis/qwen_random_11_pairs_results.csv").open()))
    if len(prev11) != 11:
        problems.append("previous measured pairs = %d, expected 11" % len(prev11))
    if len({r["pair_id"] for r in prev11}) != 11:
        problems.append("previous measured pairs are not 11 unique pair ids")
    for r in prev11:
        if int(r["total_tasks"]) != 56:
            problems.append("%s: total_tasks=%s" % (r["pair_id"], r["total_tasks"]))
        if int(r["generation_errors"]) or int(r["evaluation_errors"]):
            problems.append("%s: prior run had errors" % r["pair_id"])

    prev_ids = {r["pair_id"] for r in prev11}
    pop_ids = {r["pair_id"] for r in p55}
    if not prev_ids <= pop_ids:
        problems.append("previous measured pairs are not a subset of the 55-pair population")

    atomic = list(csv.DictReader((P20 / "source_provenance/qwen_atomic_errors.csv").open()))
    if len(atomic) != 11:
        problems.append("atomic table has %d rows, expected 11" % len(atomic))

    # ---- served model preflight (read-only) -------------------------------
    cfg = json.load((P20 / "configs/qwen_pair_experiment_v1.json").open())
    served = {}
    try:
        host = cfg["model"]["api_endpoint"].split("/api/")[0]
        with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:
            tags = json.load(r)
        m = next((x for x in tags.get("models", [])
                  if x["name"] == cfg["model"]["model_identifier"]), None)
        if m is None:
            problems.append("model %s is not served" % cfg["model"]["model_identifier"])
        else:
            det = m.get("details") or {}
            served = {"name": m["name"], "digest": m.get("digest"),
                      "parameter_size": det.get("parameter_size"),
                      "quantization_level": det.get("quantization_level")}
            if det.get("quantization_level") != "Q8_0":
                problems.append("served quantization is %r" % det.get("quantization_level"))
    except Exception as exc:
        problems.append("endpoint probe failed: %r" % exc)

    gp = cfg["generation_parameters"]
    out = {
        "experiment": "qwen_pair35_regression",
        "stage": "STAGE 0 -- audit existing artifacts",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "host": os.uname().nodename,
        "python": sys.version.split()[0],
        "read_only_sources": [str(AB), str(KIT), str(DA / "dataset"),
                              str(DA / "qwen_combination_error_calibration"), str(P20)],
        "write_root": str(NEW),
        "new_root_existed_before": bool(pre_existing),
        "created_subdirectories": SUBDIRS,
        "benchmark": {"tasks": len(man), "unique_task_ids": len(task_ids),
                      "qwen_baseline_correct": 56, "qwen_baseline_accuracy_percent": 100.0,
                      "task_correct_iff": "5 of 5 tests pass"},
        "pair_population": {"total_pairs": len(p55), "formula": "C(11,2) = 55"},
        "previously_measured_pairs": {
            "count": len(prev11),
            "pair_ids": sorted(prev_ids),
            "source": str(P20 / "analysis/qwen_random_11_pairs_results.csv"),
            "will_be_reused_not_rerun": True},
        "plan": {"target_measured_fraction": 0.35, "target_measured_pairs": 19,
                 "already_measured": 11, "new_pairs_to_execute": 8,
                 "new_generations": 8 * 56,
                 "pairs_to_predict_by_regression": 36,
                 "measured_percent": 100.0 * 19 / 55},
        "recovered_qwen_configuration": {
            "config_path": str(P20 / "configs/qwen_pair_experiment_v1.json"),
            "config_sha256": sha256_file(P20 / "configs/qwen_pair_experiment_v1.json"),
            "model_identifier": cfg["model"]["model_identifier"],
            "quantization": cfg["model"]["quantization"],
            "api_endpoint": cfg["model"]["api_endpoint"],
            "decoding": {k: gp[k]["sent"] for k in
                         ("temperature", "seed", "top_k", "top_p", "num_ctx", "num_predict")},
            "api_timeout_seconds": cfg["api_timeout_seconds"],
            "retry_policy": cfg["retry_policy"],
            "resume_behavior": cfg["resume_behavior"],
            "extractor": cfg["completion_extraction"]["extractor_identity"],
            "run_timeout_seconds": cfg["evaluation"]["run_timeout_seconds"],
            "tests_per_task": cfg["evaluation"]["tests_per_task"],
            "task_pass_criterion": cfg["evaluation"]["task_pass_criterion"],
            "evaluation_target": cfg["evaluation_target_rule"]["executed_program"],
            "served_model_observed": served},
        "cross_check_vs_qwen_random_pair20": {
            "source": str(P20_PROV),
            "items_with_prior_hash": sum(1 for r in records if r["prior_experiment_sha256"]),
            "items_changed_since": changed,
            "items_missing": missing},
        "items": records,
        "problems": problems,
        "status": "PASS" if not problems else "FAIL",
    }
    (NEW / "audits/stage0_source_audit_v1.json").write_text(json.dumps(out, indent=2) + "\n")
    with (NEW / "audits/stage0_source_audit_v1.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["item", "description", "exact_path", "kind", "status",
                                           "sha256", "size_or_count", "prior_experiment_sha256",
                                           "unchanged_since_prior_experiment"])
        w.writeheader(); w.writerows(records)

    print("new experiment root : %s (existed before: %s)" % (NEW, bool(pre_existing)))
    print("items audited       : %d   missing: %d   changed vs 20%% experiment: %d"
          % (len(records), missing, changed))
    print("benchmark           : %d tasks, %d unique task ids" % (len(man), len(task_ids)))
    print("pair population     : %d" % len(p55))
    print("previously measured : %d pairs -> %s" % (len(prev11), " ".join(sorted(prev_ids))))
    print("served model        : %s %s %s" % (served.get("name"), served.get("parameter_size"),
                                              served.get("quantization_level")))
    print("problems            : %d" % len(problems))
    for p in problems:
        print("  ! %s" % p)
    print("STAGE 0: %s" % out["status"])
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
