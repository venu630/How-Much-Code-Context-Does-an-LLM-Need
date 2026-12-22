#!/usr/bin/env python3
# PORTED 2026-11-21 for empirical_bench_claude309_v1 (per-model empirical validation, claude N=309) from <SERVER_ROOT>/empirical_bench95_v1/scripts/stage4_make_config.py; substitutions in PORT_LOG.json.
"""STAGE 4 -- per-model configs derived from the run-1 common-95 ablation configs. Only the experiment name/kind,
the output paths, the ablation block (root, the model's selected sets, counts, construction verdict, provenance) and
the change log change; every other top-level block is asserted byte-identical to the run-1 config."""
import csv, hashlib, json, sys
from pathlib import Path
C = Path("<SERVER_ROOT>")
V1 = C / "ablation_dataset_bench_claude309/rq1_bench_claude309_ablation_execution_v1"; NEW = C / "empirical_bench_claude309_v1"
EXPERIMENT = "empirical_bench_claude309_v1"; N_TASKS = 309
ms = json.loads((NEW / "selection/model_subsets.json").read_text())
build = json.loads((NEW / "audits/stage3_build.json").read_text())
assert build["result"] == "PASS" and build["n1_parity_ok"] == build["n1_parity_checked"] == 3399, build["result"]
CHANGED = {"experiment", "experiment_kind", "output", "ablation", "changes_from_baseline_config", "derived_from_config", "derived_from_config_sha256"}
for fam in ["claude"]:
    REF = V1 / "configs" / f"{fam}_bench_claude309_ablation.json"; ref = json.loads(REF.read_text()); cfg = json.loads(json.dumps(ref))
    subs = ms[fam]
    cfg["experiment"] = EXPERIMENT
    cfg["experiment_kind"] = ("empirical validation of the Section 3 selections: TMEB (Ceiling-Sweep Greedy) and EMTT (EMTT_2) for beta in {0,0.4,0.6,0.8,1}, "
                              "E in {5,7,16,48,80} pp, T in {5,7,13,27,42} %%; %d distinct combined-category sets for this model, 309 tasks of the model's own solved set (Section 2.2); "
                              "baseline NOT regenerated (Section 2.2 run-1 basis reused)" % len(subs))
    out = {}
    for k, v in ref["output"].items():
        out[k] = v.replace(str(V1), str(NEW)).replace("<category>", "<subset>") if isinstance(v, str) else v
    cfg["output"] = out
    cfg["ablation"] = {**ref["ablation"], "ablation_dataset_root": str(NEW),
        "construction_verdict": "STAGE 3 BUILD: PASS (%d failures); n=1 parity %d/%d over all 11 categories" % (build["n_failures"], build["n1_parity_ok"], build["n1_parity_checked"]),
        "construction_audit": str(NEW / "audits/stage3_build.json"), "variants_dir": str(NEW / "datasets"), "manifest_dir": str(NEW / "manifests"),
        "manifest_pattern": "<subset>_manifest_bench_claude309.jsonl", "categories": subs, "category_count": len(subs), "tasks_per_category": N_TASKS,
        "expected_variants": len(subs) * N_TASKS, "expected_generations_this_model": len(subs) * N_TASKS, "generation_unit": "(model, combined_category_set, task_id)",
        "selection_provenance": str(NEW / "selection/unique_combinations.csv"), "configuration_map": str(NEW / "selection/configurations.csv"),
        "heuristic_results": str(NEW / "heuristics"), "composition_rule": "Option A: selected per-category edit plans applied together to the baseline visible program",
        "baseline_accuracy_on_this_subset": "309/309 in the selecting run (Section 2.2); the run-1 basis of Section 3.2 is reused, not regenerated"}
    cfg["changes_from_baseline_config"] = ["experiment renamed to %s" % EXPERIMENT, "output paths repointed to the experiment root",
        "ablation.categories replaced by the %d distinct combined-category sets selected for this model" % len(subs),
        "ablation counts: %d sets x 309 tasks = %d generations" % (len(subs), len(subs) * N_TASKS),
        "NO generation parameter, retry policy, timeout, concurrency, resume rule, prompt block, extractor, evaluator, dataset or credentials setting was altered"]
    cfg["derived_from_config"] = str(REF); cfg["derived_from_config_sha256"] = hashlib.sha256(REF.read_bytes()).hexdigest()
    for key in ref:
        if key in CHANGED: continue
        if json.dumps(cfg.get(key), sort_keys=True) != json.dumps(ref.get(key), sort_keys=True): sys.exit("FROZEN BLOCK CHANGED: %s %s" % (fam, key))
    for key in ["evaluation_target", "evaluation_target_field", "evaluation_target_rule", "tests_field", "source_manifest", "source_task_root"]:
        if key in ref["ablation"]: assert cfg["ablation"][key] == ref["ablation"][key], key
    (NEW / "configs" / f"{fam}_empirical.json").write_text(json.dumps(cfg, indent=2) + "\n")
    print("config %s: %d sets, %d variants, endpoint %s, frozen blocks identical: %d" % (fam, len(subs), len(subs) * N_TASKS, cfg.get("api_endpoint"), len([k for k in ref if k not in CHANGED])))
