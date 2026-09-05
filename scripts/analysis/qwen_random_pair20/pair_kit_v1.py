#!/usr/bin/env python3
"""
Run-row infrastructure for the Qwen random-pair 20% experiment.

LINEAGE
  new     : qwen_random_pair20/scripts/pair_kit_v1.py
  derived : qwen_combination_error_calibration/scripts/combination_kit_v1.py
  which   : itself imports ablation_dataset/rq1_final56_ablation_execution_v1/
            scripts/ablation_kit_v1.py, the FINAL single-category run-row kit
  status  : NOT a copy of any scoring or request logic. ablation_kit_v1 is
            IMPORTED and its frozen re-exports (safe_read, read_jsonl,
            sent_value, load_tests, normalise_position_bin, load_kit_module,
            sha256_file) are used unchanged, so the request-construction and
            evaluation code reached from here is the same code that produced
            the released single-category results.

  changes vs combination_kit_v1:
    1. EXPERIMENT / NEW / CONFIG_PATH point at qwen_random_pair20.
    2. The three-batch layout (calibration / validation / empirical_verification)
       is REMOVED. This experiment has exactly one flat batch, so batch_root(),
       the BATCHES tuple and the `batch` argument threaded through every helper
       are gone. Fewer moving parts, and no way to write into a wrong batch.
    3. The unit of work is (pair_id, task_id). pair_id is the canonical
       "06+07" label; pair_key is its filesystem form "p06_07". Paths use
       pair_key, records carry both.
    4. Per-pair manifests live under manifests/pairs/ so they cannot collide
       with the frozen population and sample manifests in manifests/.
    5. build_run_rows additionally asserts the pair is a member of the FROZEN
       Stage 3 sample, and that the manifest declares exactly two categories
       matching the pair_id. This is the mechanical guarantee behind the
       "no pair outside the frozen random sample was executed" audit line --
       an unsampled pair cannot acquire run rows at all.
    6. Token fields are optional. Token measurement is Stage 5 and reads the
       materialised files; the builder no longer embeds counts in the manifest.

  unchanged: THE CENTRAL EXPERIMENTAL RULE.

      final_prompt_path -> the PAIRWISE-ABLATED prompt   (what the model reads)
      masked_path       -> the ORIGINAL 56-task masked.py (what is executed)
      tests_path        -> the ORIGINAL tests.json        (what is executed)

  build_run_rows asserts this rather than relying on convention: the executed
  program may never be the ablated context file and may never lie inside this
  experiment root.

Nothing here writes outside qwen_random_pair20/.
"""
import csv
import json
import sys
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
RQ1_SCRIPTS = DA / "ablation_dataset/rq1_final56_ablation_execution_v1/scripts"
NEW = DA / "qwen_random_pair20"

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

EXPERIMENT = "qwen_random_pair20"
CONFIG_PATH = NEW / "configs/qwen_pair_experiment_v1.json"
SAMPLE_MANIFEST = NEW / "manifests/random_11_pairs_seed42.csv"
MODEL_TITLE = "Qwen3-Coder-Next Q8_0"
EXPECTED_TASKS = 56
EXPECTED_PAIRS = 11
EXPECTED_TESTS_PER_TASK = ak.EXPECTED_TESTS_PER_TASK        # 5
EVALUATION_TARGET = "original benchmark masked.py"


def pair_key(pair_id):
    """'06+07' -> 'p06_07'. Filesystem form; '+' is legal but awkward in globs."""
    i, j = pair_id.split("+")
    return "p%s_%s" % (i, j)


def pair_categories(pair_id):
    """'06+07' -> [6, 7]"""
    return [int(x) for x in pair_id.split("+")]


def load_config():
    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    if config.get("experiment") != EXPERIMENT:
        raise RuntimeError("%s: wrong experiment %r" % (CONFIG_PATH, config.get("experiment")))
    if config["model"]["model_identifier"] != "qwen3-coder-next:q8_0":
        raise RuntimeError("%s: unexpected model identifier" % CONFIG_PATH)
    if config["model"]["quantization"] != "Q8_0":
        raise RuntimeError("%s: unexpected quantization" % CONFIG_PATH)
    if config["evaluation_target_rule"]["executed_program"].find("masked.py") < 0:
        raise RuntimeError("%s: evaluation target rule altered; refusing to run" % CONFIG_PATH)
    config["_config_path"] = str(CONFIG_PATH)
    return config


def sampled_pairs():
    """The FROZEN Stage 3 sample, in sampling order. The single source of truth
    for which pairs this experiment is allowed to touch."""
    rows = list(csv.DictReader(SAMPLE_MANIFEST.open()))
    if len(rows) != EXPECTED_PAIRS:
        raise RuntimeError("%s: expected %d sampled pairs, found %d"
                           % (SAMPLE_MANIFEST, EXPECTED_PAIRS, len(rows)))
    ids = [r["pair_id"] for r in rows]
    if len(set(ids)) != len(ids):
        raise RuntimeError("%s: duplicate pair_id" % SAMPLE_MANIFEST)
    return rows


def sampled_pair_ids():
    return [r["pair_id"] for r in sampled_pairs()]


def require_sampled(pair_id):
    if pair_id not in sampled_pair_ids():
        raise RuntimeError(
            "pair %r is NOT in the frozen Stage 3 sample (%s). Executing a pair "
            "outside the sample would invalidate the experiment." % (pair_id, SAMPLE_MANIFEST))


def manifest_path(pair_id):
    return NEW / "manifests/pairs" / ("%s_manifest_final56.jsonl" % pair_key(pair_id))


def dataset_dir(pair_id=None):
    base = NEW / "datasets"
    return base if pair_id is None else base / pair_key(pair_id)


def prompt_dir(pair_id=None):
    base = NEW / "prompts"
    return base if pair_id is None else base / pair_key(pair_id)


def generation_dir(pair_id=None):
    base = NEW / "raw_outputs"
    return base if pair_id is None else base / pair_key(pair_id)


def evaluation_dir(pair_id=None):
    base = NEW / "evaluated_outputs"
    return base if pair_id is None else base / pair_key(pair_id)


def available_pairs():
    d = NEW / "manifests/pairs"
    keys = sorted(p.name.split("_manifest_")[0] for p in d.glob("*_manifest_final56.jsonl"))
    return [k[1:].replace("_", "+") for k in keys]   # 'p06_07' -> '06+07'


def build_run_rows(pair_id, verify=True, verify_tests=True):
    """Run rows for one pair. Mirrors combination_kit_v1.build_run_rows."""
    require_sampled(pair_id)
    path = manifest_path(pair_id)
    if not path.exists():
        raise FileNotFoundError("Missing pair manifest: %s" % path)

    source_rows = read_jsonl(path)
    if len(source_rows) != EXPECTED_TASKS:
        raise RuntimeError("%s: expected %d rows, found %d"
                           % (path, EXPECTED_TASKS, len(source_rows)))

    want_cats = pair_categories(pair_id)
    rows = []
    for source in source_rows:
        task_id = source["task_id"]

        if source.get("pair_id") != pair_id:
            raise RuntimeError("%s:%s: pair_id is %r, expected %r"
                               % (path, task_id, source.get("pair_id"), pair_id))
        if list(source.get("pair_categories") or []) != want_cats:
            raise RuntimeError("%s:%s: pair_categories is %r, expected %r"
                               % (path, task_id, source.get("pair_categories"), want_cats))
        if source.get("combination_size") != 2:
            raise RuntimeError("%s:%s: combination_size is %r, expected 2"
                               % (path, task_id, source.get("combination_size")))
        if source.get("evaluation_target") != EVALUATION_TARGET:
            raise RuntimeError("%s:%s: evaluation_target is %r, expected %r"
                               % (path, task_id, source.get("evaluation_target"), EVALUATION_TARGET))

        prompt_path = Path(source["final_prompt_path"])
        masked_path = Path(source["masked_path_absolute"])
        tests_path = Path(source["tests_path_absolute"])
        ablated_code_path = Path(source["ablated_visible_code_path"])

        # The anti-confound assertions, unchanged in spirit from combination_kit_v1.
        if masked_path == ablated_code_path:
            raise RuntimeError("%s: evaluation target equals the ablated context file" % task_id)
        if NEW in masked_path.parents:
            raise RuntimeError("%s: evaluation target %s lies inside the pair "
                               "experiment root; it must be the original benchmark file"
                               % (task_id, masked_path))
        if NEW in tests_path.parents:
            raise RuntimeError("%s: tests %s lie inside the pair experiment root" % (task_id, tests_path))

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
            "pair_id": pair_id,
            "pair_key": pair_key(pair_id),
            "ablation_variant": pair_id,
            "pair_categories": source.get("pair_categories"),
            "pair_category_names": source.get("pair_category_names"),
            "combination_size": source.get("combination_size"),
            "sample_order": source.get("sample_order"),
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
            "baseline_visible_code_sha256": source.get("baseline_visible_code_sha256"),
            "source_manifest": str(path),
        })
    return rows
