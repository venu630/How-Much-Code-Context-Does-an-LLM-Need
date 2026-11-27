#!/usr/bin/env python3
"""STAGE 4 (LongCodeZip vs TMEB, common-95) -- configs/<fam>_empirical.json derived from the run-1 common-95 ablation configs.
Only the experiment name/kind, output paths, the ablation block (root, the family's 10 LongCodeZip configurations, counts, provenance)
and the change log change; every other top-level block is asserted byte-identical to the run-1 config."""
import csv, hashlib, json, sys
from pathlib import Path
C = Path("<SERVER_ROOT>")
V1 = C / "ablation_dataset_bench95/rq1_bench95_ablation_execution_v1"; NEW = C / "longcodezip_bench95_v1"; EXPERIMENT = "longcodezip_bench95_v1"; N_TASKS = 95
LABEL = {"qwen": "Qwen3-Coder-Next", "glm": "GLM-4.5-Air", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini"}
build = json.loads((NEW / "audits/stage3_build.json").read_text()); assert build["result"] == "PASS", build["result"]
sel = list(csv.DictReader((NEW / "selection/lcz_configurations.csv").open()))
CHANGED = {"experiment", "experiment_kind", "output", "ablation", "changes_from_baseline_config", "derived_from_config", "derived_from_config_sha256"}
for fam in ["qwen", "claude", "gpt", "glm"]:
    REF = V1 / "configs" / f"{fam}_bench95_ablation.json"; ref = json.loads(REF.read_text()); cfg = json.loads(json.dumps(ref))
    subs = [r["config"] for r in sel if r["family"] == fam]; assert len(subs) == 10, (fam, subs)
    cfg["experiment"] = EXPERIMENT
    cfg["experiment_kind"] = ("LongCodeZip comparison: %s on the 95 common-solved problems with the visible program compressed by LongCodeZip at 4 fixed rates "
                              "(0.9/0.8/0.6/0.4) and 6 calibrated rates matching the measured token reduction of the budget-aware TMEB set at 5/7/11/19/41/71 pp; "
                              "same prompts, tests, evaluator and run-1 decoding settings; baseline NOT regenerated (Table 10 basis reused)" % LABEL[fam])
    out = {}
    for k, v in ref["output"].items(): out[k] = v.replace(str(V1), str(NEW)).replace("<category>", "<config>") if isinstance(v, str) else v
    cfg["output"] = out
    cfg["ablation"] = {**ref["ablation"], "ablation_dataset_root": str(NEW), "construction_verdict": "STAGE 3 (LongCodeZip manifests): PASS (%d failures)" % build["n_failures"],
        "construction_audit": str(NEW / "audits/stage3_build.json"), "variants_dir": str(NEW / "datasets"), "manifest_dir": str(NEW / "manifests"),
        "manifest_pattern": "<config>_manifest_bench95.jsonl", "categories": subs, "category_count": len(subs), "tasks_per_category": N_TASKS,
        "expected_variants": len(subs) * N_TASKS, "expected_generations_this_model": len(subs) * N_TASKS, "generation_unit": "(model, longcodezip_configuration, task_id)",
        "selection_provenance": str(NEW / "selection/lcz_configurations.csv"), "compression_logs": str(NEW / "compression"),
        "composition_rule": "LongCodeZip compress_code_file with force_keep_pattern=[MASK]; prompt = kit prefix + compressed code + kit suffix",
        "baseline_accuracy_on_this_subset": "95/95 in the selecting run (Section 2); the Table 10 basis is reused, not regenerated"}
    cfg["changes_from_baseline_config"] = ["experiment renamed to %s" % EXPERIMENT, "output paths repointed to the LongCodeZip experiment root",
        "ablation.categories replaced by the 10 LongCodeZip configurations of this family (4 fixed + 6 calibrated)", "ablation counts: 10 configurations x 95 tasks = 950 generations",
        "NO generation parameter, retry policy, timeout, concurrency, resume rule, prompt block, extractor, evaluator, dataset or credentials setting was altered"]
    cfg["derived_from_config"] = str(REF); cfg["derived_from_config_sha256"] = hashlib.sha256(REF.read_bytes()).hexdigest()
    for key in ref:
        if key in CHANGED: continue
        if json.dumps(cfg.get(key), sort_keys=True) != json.dumps(ref.get(key), sort_keys=True): sys.exit("FROZEN BLOCK CHANGED: %s %s" % (fam, key))
    for key in ["evaluation_target", "evaluation_target_field", "evaluation_target_rule", "tests_field", "source_manifest", "source_task_root"]:
        if key in ref["ablation"]: assert cfg["ablation"][key] == ref["ablation"][key], key
    (NEW / "configs" / f"{fam}_empirical.json").write_text(json.dumps(cfg, indent=2) + "\n")
    print("config %s: %d configs, %d units, frozen blocks identical: %d" % (fam, len(subs), len(subs) * N_TASKS, len([k for k in ref if k not in CHANGED])))
