#!/usr/bin/env python3
"""
STAGE 0 -- source audit and provenance table for
qwen_combination_error_calibration.

Read-only with respect to every existing repository. Writes only into
qwen_combination_error_calibration/{source_provenance,audits}.

No model is called, no benchmark program is executed, no test is run.
"""
import csv, hashlib, json, os, sys
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
KIT = DA / "common_solved_kit"
AB = DA / "ablation_dataset"
RQ1 = AB / "rq1_final56_ablation_execution_v1"
TC = AB / "token_counts_v1"
OLD = DA / "old_dataset_198"
DS = DA / "dataset"
NEW = DA / "qwen_combination_error_calibration"

ITEMS = [
    ("01", "56-task common-solved source manifest", KIT / "dataset/manifest.jsonl", "file"),
    ("01b", "56-task dataset provenance", KIT / "dataset/provenance.json", "file"),
    ("02", "56-task task directories", KIT / "dataset/tasks", "dir"),
    ("02b", "56-task model-facing prompts (baseline)", KIT / "prompts", "dir"),
    ("02c", "56-task manifest with prompts", KIT / "manifest_with_prompts.jsonl", "file"),
    ("03", "final 11 single-category ablation datasets", AB / "datasets", "dir"),
    ("03b", "final 11 single-category ablation manifests", AB / "manifests", "dir"),
    ("03c", "ablation manifest index (canonical task order)", AB / "manifest_index.json", "file"),
    ("03d", "frozen baseline ownership spans (edit plan source)", AB / "ownership/baseline_ownership.jsonl", "file"),
    ("03e", "frozen ownership per-variant summary", AB / "ownership/baseline_ownership_summary.jsonl", "file"),
    ("03f", "Option B carve-outs", AB / "ownership/option_b_carveouts.jsonl", "file"),
    ("03g", "ownership/transform implementation (FINAL)", AB / "scripts/final56_ownership_v2.py", "file"),
    ("03h", "single-category dataset builder (FINAL)", AB / "scripts/build_final56_ablation_datasets_v2.py", "file"),
    ("03i", "single-category manifest builder (FINAL)", AB / "scripts/build_final56_manifests_v2.py", "file"),
    ("03j", "construction integrity audit (Stage 14)", AB / "audits/final_all_11_integrity/stage14_final_integrity_report.txt", "file"),
    ("04", "11 single-category Qwen results (long)", RQ1 / "results/ablation_results_long.csv", "file"),
    ("04b", "11 single-category Qwen results (per-category)", RQ1 / "results/category_accuracy_summary.csv", "file"),
    ("04c", "cross-model category error summary", RQ1 / "results/category_error_summary.csv", "file"),
    ("04d", "Qwen ablation raw generations", RQ1 / "generation/qwen", "dir"),
    ("04e", "Qwen ablation evaluations", RQ1 / "evaluation/qwen", "dir"),
    ("05", "baseline Qwen results (56/56 evidence in manifest)", KIT / "dataset/manifest.jsonl", "file"),
    ("05b", "baseline Qwen frozen generations", KIT / "baseline_generations/qwen", "dir"),
    ("05c", "baseline evaluator reproduction audit", RQ1 / "audits/baseline_evaluator_reproduction_report.txt", "file"),
    ("06", "Qwen model configuration (ablation execution, FINAL)", RQ1 / "configs/qwen_final56_ablation.json", "file"),
    ("06b", "Qwen baseline model configuration", KIT / "configs/qwen.json", "file"),
    ("07", "Qwen generator entry point (FINAL)", RQ1 / "scripts/generate_qwen_final56_ablation_v1.py", "file"),
    ("07b", "shared generation driver (FINAL)", RQ1 / "scripts/generate_common_v1.py", "file"),
    ("07c", "frozen kit Qwen generator (verbatim request fn)", KIT / "scripts/generate_qwen.py", "file"),
    ("07d", "ablation run-row kit (evaluation-target rule)", RQ1 / "scripts/ablation_kit_v1.py", "file"),
    ("07e", "frozen kit common module", KIT / "scripts/common_kit.py", "file"),
    ("08", "unified extractor / post-processing", KIT / "scripts/58a_extract_unified_final454.py", "file"),
    ("08b", "extractor base: first-fence (gpt/glm/qwen)", KIT / "scripts/52a_extract_gpt54mini_final454.py", "file"),
    ("08c", "extractor base: longest-fence + prose scoring", KIT / "scripts/53a_extract_claude46_final454.py", "file"),
    ("09", "offline evaluator (ablation entry point, FINAL)", RQ1 / "scripts/evaluate_final56_ablation_v1.py", "file"),
    ("09b", "frozen kit evaluator (process_one, authoritative)", KIT / "scripts/evaluate_kit.py", "file"),
    ("10", "Qwen code-token results (per task x category)", TC / "results/ablation_token_counts_long.csv", "file"),
    ("10b", "Qwen code-token category summary", TC / "results/category_token_summary.csv", "file"),
    ("10c", "Qwen tokenizer configuration", TC / "configs/qwen_tokenizer.json", "file"),
    ("10d", "token counting implementation", TC / "scripts/count_final56_ablation_tokens_v1.py", "file"),
    ("10e", "baseline 56-program token counter (tokenizer origin)", KIT / "scripts/count_tokens_56_programs.py", "file"),
    ("11", "single-category token reduction vs error join", RQ1 / "results/token_reduction_vs_error.csv", "file"),
    ("12", "TMEB implementation", None, "missing"),
    ("13", "EMTT implementation", None, "missing"),
    ("14", "MILP implementation", None, "missing"),
    ("12b", "TMEB outputs, PRIOR 198-task experiment (reference only)", OLD / "rq2_empirical/inputs/Token_Maximization_Fix_Err_budget_qwen3-coder-next.csv", "file"),
    ("13b", "EMTT outputs, PRIOR 198-task experiment (reference only)", OLD / "rq2_empirical/inputs/Error_Minimization_with_Fixed_token_Budget_v2_qwen3-coder-next.csv", "file"),
    ("14b", "heuristic-vs-MILP comparison consumer (prior)", OLD / "rq2_empirical/rq2_qwen_compare_heuristics.py", "file"),
    ("15", "prior combination experiment (198 tasks, reference)", OLD / "experiments/rq2_empirical_qwen_v1/summaries/qwen_empirical_combination_results.csv", "file"),
    ("15b", "prior combination builder (198 tasks, reference)", OLD / "rq2_empirical/rq2_build_combination_datasets.py", "file"),
    ("15c", "prior combination manifest builder (reference)", OLD / "rq2_empirical/rq2_build_combination_manifest.py", "file"),
    ("15d", "prior combination token measurement (reference)", OLD / "rq2_empirical/rq2_measure_token_counts.py", "file"),
    ("16", "454-task benchmark construction repo", DS, "dir"),
]

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def dir_digest(p):
    """Deterministic digest over relative paths + file hashes."""
    entries = []
    for root, dirs, files in os.walk(p):
        dirs.sort()
        for name in sorted(files):
            fp = Path(root) / name
            entries.append(f"{fp.relative_to(p)}:{sha256_file(fp)}")
    h = hashlib.sha256("\n".join(entries).encode()).hexdigest()
    return h, len(entries)

rows = []
for num, label, path, kind in ITEMS:
    if kind == "missing" or path is None:
        rows.append(dict(item=num, description=label, exact_path="NOT FOUND ON THIS HOST",
                         kind="missing", version_or_hash="", size_or_count="",
                         status="MISSING", notes="no implementation source located anywhere under dont_archive or $HOME"))
        continue
    if not path.exists():
        rows.append(dict(item=num, description=label, exact_path=str(path), kind=kind,
                         version_or_hash="", size_or_count="", status="MISSING", notes="path does not exist"))
        continue
    if kind == "file":
        rows.append(dict(item=num, description=label, exact_path=str(path), kind="file",
                         version_or_hash=sha256_file(path), size_or_count=str(path.stat().st_size),
                         status="OK", notes=""))
    else:
        d, n = dir_digest(path)
        rows.append(dict(item=num, description=label, exact_path=str(path), kind="dir",
                         version_or_hash=d, size_or_count=f"{n} files", status="OK",
                         notes="sha256 over sorted relpath:filehash listing"))

out_csv = NEW / "source_provenance/stage0_source_provenance_v1.csv"
with out_csv.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)

meta = dict(
    experiment="qwen_combination_error_calibration",
    stage="STAGE 0 -- repository and experiment audit",
    generated_at=datetime.now(timezone.utc).isoformat(),
    host=os.uname().nodename,
    python=sys.version.split()[0],
    read_only_sources=[str(KIT), str(AB), str(DS), str(OLD)],
    write_root=str(NEW),
    items=rows,
    ok=sum(1 for r in rows if r["status"] == "OK"),
    missing=sum(1 for r in rows if r["status"] == "MISSING"),
)
(NEW / "source_provenance/stage0_source_provenance_v1.json").write_text(json.dumps(meta, indent=2))
print(f"wrote {out_csv}")
print("items OK=%d  MISSING=%d" % (meta["ok"], meta["missing"]))
for r in rows:
    if r["status"] != "OK":
        print("  MISSING:", r["item"], r["description"])
