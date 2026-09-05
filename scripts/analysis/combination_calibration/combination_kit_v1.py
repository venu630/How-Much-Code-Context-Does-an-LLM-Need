#!/usr/bin/env python3
"""
Run-row infrastructure for the Qwen combination experiment.

LINEAGE
  new     : qwen_combination_error_calibration/scripts/combination_kit_v1.py
  derived : ablation_dataset/rq1_final56_ablation_execution_v1/scripts/ablation_kit_v1.py
  status  : NOT a copy. ablation_kit_v1 is IMPORTED and its frozen re-exports
            (safe_read, read_jsonl, sent_value, load_tests,
            normalize_position_bin, load_kit_module, sha256_file) are used
            unchanged, so the request-construction and evaluation code reached
            from here is the same code that produced the released results.

  changes : the unit of work is (subset_id, task_id) instead of
            (category, task_id); manifests, prompts, generations and
            evaluations live under this experiment root; the config is this
            experiment config rather than the single-category one.

  unchanged: THE CENTRAL EXPERIMENTAL RULE.

      final_prompt_path -> the COMBINATION-ABLATED prompt   (what the model reads)
      masked_path       -> the ORIGINAL 56-task masked.py   (what is executed)
      tests_path        -> the ORIGINAL tests.json          (what is executed)

  build_run_rows asserts this rather than relying on convention: the executed
  program may never be the ablated context file and may never lie inside this
  experiment root.

Nothing here writes outside qwen_combination_error_calibration/.
"""
import json
import sys
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
RQ1_SCRIPTS = DA / "ablation_dataset/rq1_final56_ablation_execution_v1/scripts"
NEW = DA / "qwen_combination_error_calibration"

sys.dont_write_bytecode = True
if str(RQ1_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(RQ1_SCRIPTS))

import ablation_kit_v1 as ak       # noqa: E402  imported, never edited

# Frozen helpers, re-exported so this module never reimplements them.
safe_read = ak.safe_read
read_jsonl = ak.read_jsonl
sent_value = ak.sent_value
load_tests = ak.load_tests
normalize_position_bin = ak.normalize_position_bin
load_kit_module = ak.load_kit_module
sha256_file = ak.sha256_file

EXPERIMENT = "qwen_combination_error_calibration"
CONFIG_PATH = NEW / "configs/qwen_combination_experiment_v1.json"
MODEL_TITLE = "Qwen3-Coder-Next Q8_0"
EXPECTED_TASKS = 56
EXPECTED_TESTS_PER_TASK = ak.EXPECTED_TESTS_PER_TASK        # 5
EVALUATION_TARGET = "original benchmark masked.py"
BATCHES = ("calibration", "validation", "empirical_verification")


def load_config():
    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    if config.get("experiment") != EXPERIMENT:
        raise RuntimeError("%s: wrong experiment %r" % (CONFIG_PATH, config.get("experiment")))
    if config["model"]["model_identifier"] != "qwen3-coder-next:q8_0":
        raise RuntimeError("%s: unexpected model identifier" % CONFIG_PATH)
    if config["evaluation_target_rule"]["executed_program"].find("masked.py") < 0:
        raise RuntimeError("%s: evaluation target rule altered; refusing to run" % CONFIG_PATH)
    config["_config_path"] = str(CONFIG_PATH)
    return config


def batch_root(batch):
    if batch not in BATCHES:
        raise ValueError("unknown batch %r" % batch)
    return NEW / batch


def manifest_path(batch, subset_id):
    return batch_root(batch) / "manifests" / ("%s_manifest_final56.jsonl" % subset_id)


def generation_dir(batch, subset_id=None):
    base = batch_root(batch) / "raw_outputs"
    return base if subset_id is None else base / subset_id


def evaluation_dir(batch, subset_id=None):
    base = batch_root(batch) / "evaluated_outputs"
    return base if subset_id is None else base / subset_id


def available_subsets(batch):
    d = batch_root(batch) / "manifests"
    return sorted(p.name.split("_manifest_")[0] for p in d.glob("*_manifest_final56.jsonl"))


def build_run_rows(batch, subset_id, verify=True, verify_tests=True):
    """Run rows for one combination. Mirrors ablation_kit_v1.build_run_rows."""
    path = manifest_path(batch, subset_id)
    if not path.exists():
        raise FileNotFoundError("Missing combination manifest: %s" % path)

    source_rows = read_jsonl(path)
    if len(source_rows) != EXPECTED_TASKS:
        raise RuntimeError("%s: expected %d rows, found %d"
                           % (path, EXPECTED_TASKS, len(source_rows)))

    rows = []
    for source in source_rows:
        task_id = source["task_id"]

        if source.get("subset_id") != subset_id:
            raise RuntimeError("%s:%s: subset_id is %r, expected %r"
                               % (path, task_id, source.get("subset_id"), subset_id))
        if source.get("evaluation_target") != EVALUATION_TARGET:
            raise RuntimeError("%s:%s: evaluation_target is %r, expected %r"
                               % (path, task_id, source.get("evaluation_target"), EVALUATION_TARGET))

        prompt_path = Path(source["final_prompt_path"])
        masked_path = Path(source["masked_path_absolute"])
        tests_path = Path(source["tests_path_absolute"])
        ablated_code_path = Path(source["ablated_visible_code_path"])

        # The anti-confound assertions, unchanged in spirit from ablation_kit_v1.
        if masked_path == ablated_code_path:
            raise RuntimeError("%s: evaluation target equals the ablated context file" % task_id)
        if NEW in masked_path.parents:
            raise RuntimeError("%s: evaluation target %s lies inside the combination "
                               "experiment root; it must be the original benchmark file"
                               % (task_id, masked_path))

        if verify:
            if not prompt_path.exists():
                raise FileNotFoundError("%s: missing prompt %s" % (task_id, prompt_path))
            digest = sha256_file(prompt_path)
            if digest != source["ablated_full_prompt_sha256"]:
                raise RuntimeError("%s: prompt digest mismatch for %s" % (task_id, prompt_path))
            if not masked_path.exists():
                raise FileNotFoundError("%s: missing evaluation target %s" % (task_id, masked_path))
            mask_count = safe_read(masked_path).count("[MASK]")
            if mask_count != 1:
                raise RuntimeError("%s: %s contains %d [MASK] placeholders, expected 1"
                                   % (task_id, masked_path, mask_count))
            if not tests_path.exists():
                raise FileNotFoundError("%s: missing tests %s" % (task_id, tests_path))
            if verify_tests:
                n = len(load_tests(tests_path))
                if n != EXPECTED_TESTS_PER_TASK:
                    raise RuntimeError("%s: %s has %d tests, expected %d"
                                       % (task_id, tests_path, n, EXPECTED_TESTS_PER_TASK))

        rows.append({
            "task_id": task_id,
            "problem_id": source.get("problem_id"),
            "node_type": source.get("node_type"),
            "mask_position_bin": normalize_position_bin(source.get("mask_position_bin"), task_id),
            "mask_position_bin_original": source.get("mask_position_bin"),
            "subset_id": subset_id,
            "ablation_variant": subset_id,
            "combination_categories": source.get("combination_categories"),
            "combination_category_names": source.get("combination_category_names"),
            "combination_size": source.get("combination_size"),
            "batch": batch,
            # what the model reads
            "final_prompt_path": str(prompt_path),
            "prompt_sha256": source["ablated_full_prompt_sha256"],
            # what is executed -- the ORIGINAL benchmark files
            "masked_path": str(masked_path),
            "tests_path": str(tests_path),
            "evaluation_target": EVALUATION_TARGET,
            # provenance only, never executed
            "ablated_visible_code_path": str(ablated_code_path),
            "ablated_visible_code_sha256": source.get("ablated_visible_code_sha256"),
            "baseline_full_prompt_sha256": source.get("baseline_full_prompt_sha256"),
            "baseline_token_count": source.get("baseline_token_count"),
            "ablated_token_count": source.get("ablated_token_count"),
            "source_manifest": str(path),
        })
    return rows
