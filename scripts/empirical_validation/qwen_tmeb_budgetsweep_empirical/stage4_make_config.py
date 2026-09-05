#!/usr/bin/env python3
"""
STAGE 4a -- derive this experiment's Qwen config from the validated one.

The validated configs/qwen_hev.json is loaded and ONLY these fields change:
  experiment name, output paths, ablation root/dirs, and the category subset
  list (this experiment's two TMEB(E=10 pp) combinations).

Every generation parameter, timeout, retry policy, concurrency, resume rule,
prompt block, extractor block and evaluator block is asserted byte-identical to
the validated config after the edit. Any difference aborts.
"""
import json, sys
from pathlib import Path

DA  = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
HEV = DA / "heuristic_empirical_validation_v1"
NEW = DA / "qwen_tmeb_budgetsweep_empirical"
EXPERIMENT = "qwen_tmeb_budgetsweep_empirical"
import csv
SUBSETS = [r["subset_id"] for r in
           csv.DictReader((NEW / "selection/physical_subsets.csv").open())]
assert SUBSETS, "selection/physical_subsets.csv is empty"
N_TASKS = 56

ref = json.loads((HEV / "configs/qwen_hev.json").read_text())
cfg = json.loads(json.dumps(ref))          # deep copy

cfg["experiment"] = EXPERIMENT
cfg["experiment_kind"] = ("TMEB(error budget = 10 pp) selected combinations, "
                          "beta in {0, 0.4, 0.61, 0.8, 1.0}, 56 common-solved tasks, Qwen only")
cfg["output"] = {
    **ref["output"],
    "experiment_root": str(NEW),
    "generation_dir": str(NEW / "raw_outputs/qwen"),
    "evaluation_dir": str(NEW / "evaluated_outputs/qwen"),
    "results_dir": str(NEW / "analysis"),
    "audits_dir": str(NEW / "audits"),
    "reports_dir": str(NEW / "reports"),
    "logs_dir": str(NEW / "logs"),
}
cfg["ablation"] = {
    **ref["ablation"],
    "ablation_dataset_root": str(NEW),
    "construction_verdict": "STAGE 3 BUILD: PASS (0 failures); n=1 parity 224/224; "
                            "byte-parity vs prior validated build 56/56 + 56/56",
    "construction_audit": str(NEW / "audits/stage3_build.json"),
    "variants_dir": str(NEW / "datasets"),
    "manifest_dir": str(NEW / "manifests"),
    "categories": SUBSETS,
    "category_count": len(SUBSETS),
    "expected_variants": len(SUBSETS) * N_TASKS,
    "expected_generations_this_model": len(SUBSETS) * N_TASKS,
    "selection_provenance": str(NEW / "selection/physical_subsets.csv"),
}
cfg["changes_from_baseline_config"] = [
    "experiment renamed to qwen_tmeb_budgetsweep_empirical",
    "output paths repointed to the new versioned experiment root",
    "ablation.categories replaced by the two unique TMEB(E=10 pp) combinations",
    "NO generation parameter, retry policy, timeout, concurrency, resume rule, "
    "extractor or evaluator setting was altered",
]

# ---- hard guard: nothing that touches decoding, prompting or scoring moved ----
FROZEN = ["model_identifier", "model_version_tag", "quantization", "api_provider",
          "api_endpoint", "client_library", "client_library_version",
          "server_environment", "generation_parameters", "max_output_tokens",
          "api_timeout_seconds", "script_level_max_retries",
          "implicit_client_retries", "retry_policy", "concurrency",
          "execution_mode", "sleep_seconds_between_tasks", "resume_behavior",
          "prompt", "completion_extraction", "evaluation", "dataset",
          "credentials", "baseline_config_sha256", "model_family"]
bad = [k for k in FROZEN if json.dumps(cfg[k], sort_keys=True) != json.dumps(ref[k], sort_keys=True)]
if bad:
    raise SystemExit("frozen configuration fields were altered: %s" % bad)

for k in ("evaluation_target", "evaluation_target_field", "evaluation_target_rule",
          "tests_field", "source_manifest", "source_task_root", "tasks_per_category"):
    if cfg["ablation"][k] != ref["ablation"][k]:
        raise SystemExit("ablation.%s was altered" % k)

out = Path(sys.argv[1]) if len(sys.argv) > 1 else NEW / "configs/qwen_hev.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(cfg, indent=2) + "\n")
print("wrote %s" % out)
print("frozen fields identical to the validated config: PASS (%d blocks)" % len(FROZEN))
print("categories: %s   expected generations: %d" % (SUBSETS, len(SUBSETS) * N_TASKS))
print("decoding sent: " + json.dumps({k: v["sent"] for k, v in cfg["generation_parameters"].items()}))
