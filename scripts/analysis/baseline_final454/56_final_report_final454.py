#!/usr/bin/env python3
"""
Stage 16: final four-model comparison for the final-454 baseline.

Produces:
  experiments/final454_reports/final454_four_model_comparison.txt
  experiments/final454_reports/final454_four_model_comparison.json
  experiments/final454_reports/baseline_results.tex

Every number is computed from the result and generation-index files. Nothing
is hard-coded.
"""
import json, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, "scripts/baseline_final454")
import common_final454 as cf

OUT = cf.PROJECT_ROOT / "experiments/final454_reports"
OUT.mkdir(parents=True, exist_ok=True)

MODELS = [
    ("qwen",   "Qwen3-Coder-Next Q8_0", "Qwen3-Coder-Next",
     "experiments/qwen_final454/offline_outputs/qwen3_coder_next_q8/qwen_offline_screening_results.jsonl",
     "experiments/qwen_final454/raw_generations/qwen3_coder_next_q8/qwen_raw_generation_index.jsonl"),
    ("claude", "Claude Sonnet 4.6", "Claude Sonnet 4.6",
     "experiments/claude46_final454/offline_outputs/claude46/claude_offline_screening_results.jsonl",
     "experiments/claude46_final454/raw_generations/claude46/claude46_raw_generation_index.jsonl"),
    ("gpt",    "GPT-5.4-mini", "GPT-5.4-mini",
     "experiments/gpt54mini_final454/offline_outputs/gpt54mini/gpt_offline_screening_results.jsonl",
     "experiments/gpt54mini_final454/raw_generations/gpt54mini/gpt54mini_raw_generation_index.jsonl"),
    ("glm",    "GLM-4.5-Air Q5_K_M", "GLM-4.5-Air",
     "experiments/glm45air_final454/offline_outputs/glm45air_q5km/glm_offline_screening_results.jsonl",
     "experiments/glm45air_final454/raw_generations/glm45air_q5km/glm45air_raw_generation_index.jsonl"),
]

NODES = ["If", "For", "While"]
POSITIONS = ["first", "mid", "last"]
POS_LABEL = {"first": "First third", "mid": "Middle third", "last": "Last third"}
FAILS = ["syntax_error", "runtime_error", "timeout", "output_mismatch"]
FAIL_LABEL = {"syntax_error": "Syntax failure", "runtime_error": "Runtime error",
              "timeout": "Timeout", "output_mismatch": "Output mismatch"}

manifest = cf.read_jsonl(cf.PREPARED_MANIFEST)
N = len(manifest)
node_counts = Counter(r["node_type"] for r in manifest)
pos_counts = Counter(r["mask_position_bin"] for r in manifest)

data = {}
for key, title, short, respath, idxpath in MODELS:
    res = [json.loads(l) for l in open(respath)]
    idx = [json.loads(l) for l in open(idxpath)]
    cfg = cf.load_config(key)
    secs = [r["generation_seconds"] for r in idx
            if isinstance(r.get("generation_seconds"), (int, float))]
    d = {
        "title": title, "short": short,
        "config": cfg,
        "n": len(res),
        "correct": sum(1 for r in res if r["full_pass"]),
        "syntax_ok": sum(1 for r in res if r["syntax_ok"]),
        "tests_passed": sum(r["passed_tests"] for r in res),
        "tests_total": len(res) * cf.EXPECTED_TESTS_PER_TASK,
        "dist": {k: sum(1 for r in res if r["passed_tests"] == k) for k in range(6)},
        "node": {nt: sum(1 for r in res if r["node_type"] == nt and r["full_pass"]) for nt in NODES},
        "pos": {p: sum(1 for r in res if r["mask_position_bin"] == p and r["full_pass"]) for p in POSITIONS},
        "fail": {f: sum(1 for r in res if r.get("failure_reason") == f) for f in FAILS},
        "variant": Counter(r["best_variant"] for r in res).most_common(),
        "gen": {
            "tasks": len(idx),
            "errors": sum(1 for r in idx if r.get("status") == "error"),
            "total_s": sum(secs), "mean_s": sum(secs) / len(secs),
            "min_s": min(secs), "max_s": max(secs),
        },
    }
    d["accuracy"] = d["correct"] / d["n"]
    data[key] = d

unified = json.load(open("/tmp/unified_extractor_experiment.json"))

# ---------------------------------------------------------------- text report
L = []
L.append("FINAL-454 FOUR-MODEL BASELINE COMPARISON")
L.append("=" * 78)
L.append("benchmark: %s" % cf.BENCHMARK_ROOT)
L.append("tasks: %d   tests per task: %d   pass criterion: 5 of 5"
         % (N, cf.EXPECTED_TESTS_PER_TASK))
L.append("")
L.append("%-24s %10s %9s %10s %14s" % ("model", "correct", "accuracy", "syntax OK", "tests passed"))
L.append("-" * 78)
for key, *_ in MODELS:
    d = data[key]
    L.append("%-24s %6d/%d %9.4f %6d/%d %8d/%d"
             % (d["title"], d["correct"], d["n"], d["accuracy"],
                d["syntax_ok"], d["n"], d["tests_passed"], d["tests_total"]))
L.append("")
L.append("PASSED-TEST DISTRIBUTION")
L.append("%-24s %6s %6s %6s %6s %6s %6s" % ("model", "0/5", "1/5", "2/5", "3/5", "4/5", "5/5"))
for key, *_ in MODELS:
    d = data[key]
    L.append("%-24s %6d %6d %6d %6d %6d %6d" % (d["title"], *[d["dist"][k] for k in range(6)]))
L.append("")
L.append("ACCURACY BY MASKED NODE TYPE")
L.append("%-24s %16s %16s %16s" % ("model", *["%s (n=%d)" % (nt, node_counts[nt]) for nt in NODES]))
for key, *_ in MODELS:
    d = data[key]
    L.append("%-24s %16s %16s %16s" % (d["title"], *[
        "%3d  %.4f" % (d["node"][nt], d["node"][nt] / node_counts[nt]) for nt in NODES]))
L.append("")
L.append("ACCURACY BY MASK POSITION")
L.append("%-24s %16s %16s %16s" % ("model", *["%s (n=%d)" % (p, pos_counts[p]) for p in POSITIONS]))
for key, *_ in MODELS:
    d = data[key]
    L.append("%-24s %16s %16s %16s" % (d["title"], *[
        "%3d  %.4f" % (d["pos"][p], d["pos"][p] / pos_counts[p]) for p in POSITIONS]))
L.append("")
L.append("FAILURE MODES (tasks below 5/5)")
L.append("%-24s %14s %14s %9s %16s" % ("model", "syntax", "runtime", "timeout", "output mismatch"))
for key, *_ in MODELS:
    d = data[key]
    L.append("%-24s %14d %14d %9d %16d"
             % (d["title"], d["fail"]["syntax_error"], d["fail"]["runtime_error"],
                d["fail"]["timeout"], d["fail"]["output_mismatch"]))
L.append("")
L.append("GENERATION STATISTICS")
L.append("%-24s %8s %8s %12s %10s %8s %8s"
         % ("model", "tasks", "errors", "total s", "mean s", "min s", "max s"))
for key, *_ in MODELS:
    g = data[key]["gen"]
    L.append("%-24s %8d %8d %12.2f %10.2f %8.2f %8.2f"
             % (data[key]["title"], g["tasks"], g["errors"], g["total_s"],
                g["mean_s"], g["min_s"], g["max_s"]))
L.append("")
L.append("PRIMARY = UNIFIED EXTRACTOR; SECONDARY = MODEL-SPECIFIC EXTRACTORS")
L.append("%-24s %10s %10s %8s" % ("model", "model-spec", "unified", "delta"))
for key, *_ in MODELS:
    u = unified[key]
    L.append("%-24s %6d/%d %6d/%d %+8d"
             % (data[key]["title"], u["current"], N, u["unified"], N, u["gain"]))
report_txt = "\n".join(L) + "\n"
(OUT / "final454_four_model_comparison.txt").write_text(report_txt, encoding="utf-8")

json.dump({k: {kk: vv for kk, vv in v.items() if kk != "config"} for k, v in data.items()},
          open(OUT / "final454_four_model_comparison.json", "w"), indent=2, default=str)
print(report_txt)
print("wrote", OUT / "final454_four_model_comparison.txt")
