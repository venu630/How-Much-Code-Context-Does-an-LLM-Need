#!/usr/bin/env python3
# PORTED 2026-11-29 for heldout_claude309_v1 (held-out validation, claude: H=214 problems of the own solved set outside the common 95) from <SERVER_ROOT>/empirical_bench_claude309_v1/scripts/empirical_kit_v1.py; substitutions in PORT_LOG.json.
# PORTED 2026-11-21 for heldout_claude309_v1 (per-model empirical validation, claude N=309) from <SERVER_ROOT>/ablation_dataset_bench_claude309/rq1_bench_claude309_ablation_execution_v1/scripts/ablation_kit_v1.py; substitutions in PORT_LOG.json.
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/ablation_kit_v1.py by build_model_study_bench.py (execution)
# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/ablation_kit_v1.py onto the 309-task bench_claude309 ablation
# by port_exec_bench_claude309.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.
# PORTED 2026-10-28 from rq1_final56_ablation_execution_v1/scripts/ablation_kit_v1.py onto the
# 309-task final_dataset ablation by port_exec_scripts_bench_claude309.py; mechanical
# path/count substitutions only, see PORT_LOG.json.
"""
Shared infrastructure for rq1_bench_claude309_ablation_execution_v1.

LINEAGE
  new     : rq1_bench_claude309_ablation_execution_v1/scripts/ablation_kit_v1.py
  derived : common_solved_kit/scripts/common_kit.py
  changes : common_kit is IMPORTED, never copied. Every reused helper
            (safe_read, read_jsonl, write_jsonl, sent_value, load_secret_env,
            load_tests, normalize_position_bin) is re-exported from it so the
            baseline implementations remain the only implementations. What is
            added here is an ablation config loader, a loader for the frozen
            kit modules, and the per-category run-manifest builder.

THE CENTRAL EXPERIMENTAL RULE lives in build_run_rows() and nowhere else:

    final_prompt_path  ->  the ABLATED prompt      (what the model reads)
    masked_path        ->  the ORIGINAL masked.py  (what is executed)
    tests_path         ->  the ORIGINAL tests.json (what is executed)

The evaluator reads row['masked_path'] and row['tests_path'], so it targets
the original 309-task benchmark program. visible_code_ablated.py is recorded
for provenance and is never opened for execution. build_run_rows() asserts
this explicitly rather than relying on convention.

Nothing in this module writes to the benchmark, the ablation dataset, the
manifests or the kit. Every path it opens outside the experiment root is
opened read-only.
"""

import hashlib
import importlib.util
import json
import sys
from pathlib import Path

# Importing the frozen kit modules would otherwise write .pyc caches into
# common_solved_kit/scripts/__pycache__. No source file is altered by that,
# but the kit is a read-only historical artifact and should stay byte-clean,
# so bytecode writing is disabled before the first kit import.
sys.dont_write_bytecode = True

EXPERIMENT = "heldout_claude309_v1"

SCRIPTS_DIR = Path(__file__).resolve().parent
EXPERIMENT_ROOT = SCRIPTS_DIR.parent
ABLATION_ROOT = EXPERIMENT_ROOT  # combined-variant manifests/datasets live in this experiment root

KIT_ROOT = Path(
    "<SERVER_ROOT>/solved_kit_bench_claude309"
)
KIT_SCRIPTS = KIT_ROOT / "scripts"

if str(KIT_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(KIT_SCRIPTS))

import common_kit as cf  # noqa: E402  frozen baseline module, imported not copied

# Re-exported verbatim from the baseline.
safe_read = cf.safe_read
read_jsonl = cf.read_jsonl
write_jsonl = cf.write_jsonl
sent_value = cf.sent_value
load_secret_env = cf.load_secret_env
load_tests = cf.load_tests
normalize_position_bin = cf.normalize_position_bin

CONFIG_DIR = EXPERIMENT_ROOT / "configs"
MANIFEST_DIR = ABLATION_ROOT / "manifests"
VARIANTS_DIR = ABLATION_ROOT / "datasets"

MODEL_FAMILIES = ["claude"]  # per-model study

MODEL_TITLES = {
    "qwen": "Qwen3-Coder-Next Q8_0",
    "claude": "Claude Sonnet 4.6",
    "gpt": "GPT-5.4-mini",
    "glm": "GLM-4.5-Air Q5_K_M",
}

EXPECTED_CATEGORY_COUNT = 11
EXPECTED_TASKS_PER_CATEGORY = 214  # held-out tasks
EXPECTED_VARIANTS = 3399
EXPECTED_TESTS_PER_TASK = cf.EXPECTED_TESTS_PER_TASK  # 5

EVALUATION_TARGET = "original benchmark masked.py"


def load_config(model_family):
    """Load configs/<family>_bench_claude309_ablation.json with hard identity guards."""
    if model_family not in MODEL_FAMILIES:
        raise ValueError(
            f"Unknown model family {model_family!r}; "
            f"expected one of {MODEL_FAMILIES}"
        )

    config_path = CONFIG_DIR / f"{model_family}_empirical.json"

    if not config_path.exists():
        raise FileNotFoundError(f"Missing configuration file: {config_path}")

    config = json.loads(config_path.read_text(encoding="utf-8"))

    if config.get("experiment") != EXPERIMENT:
        raise RuntimeError(
            f"{config_path}: experiment is {config.get('experiment')!r}, "
            f"expected {EXPERIMENT!r}"
        )

    if config.get("model_family") != model_family:
        raise RuntimeError(
            f"{config_path}: model_family is {config.get('model_family')!r}, "
            f"expected {model_family!r}"
        )

    ablation = config.get("ablation", {})

    if ablation.get("evaluation_target") != EVALUATION_TARGET:
        raise RuntimeError(
            f"{config_path}: evaluation_target is "
            f"{ablation.get('evaluation_target')!r}, expected "
            f"{EVALUATION_TARGET!r}. Refusing to run."
        )

    if len(ablation.get("categories", [])) != ablation.get("category_count"):  # number of selected sets
        raise RuntimeError(
            f"{config_path}: expected {EXPECTED_CATEGORY_COUNT} categories, "
            f"found {len(ablation.get('categories', []))}"
        )

    config["_config_path"] = str(config_path)
    return config


def load_kit_module(filename, alias):
    """
    Load a frozen common_solved_kit script as a module.

    The kit file is executed as-is and never edited. Importing rather than
    copying is what makes the reused request-construction and evaluation code
    verbatim rather than merely similar.
    """
    path = KIT_SCRIPTS / filename

    if not path.exists():
        raise FileNotFoundError(f"Missing frozen kit module: {path}")

    if alias in sys.modules:
        return sys.modules[alias]

    spec = importlib.util.spec_from_file_location(alias, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[alias] = module
    spec.loader.exec_module(module)
    return module


def categories(config):
    return list(config["ablation"]["categories"])


def manifest_path(category):
    return MANIFEST_DIR / f"{category}_manifest_heldout_claude309.jsonl"


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def build_run_rows(category, verify=True, verify_tests=True):
    """
    Build the run rows for one ablation category.

    Returns rows shaped for both the generators and the frozen baseline
    evaluator: 'final_prompt_path' is the ablated prompt, while 'masked_path'
    and 'tests_path' point at the ORIGINAL 309-task benchmark files.
    """
    path = manifest_path(category)

    if not path.exists():
        raise FileNotFoundError(f"Missing ablation manifest: {path}")

    manifest_rows = read_jsonl(path)

    if len(manifest_rows) != EXPECTED_TASKS_PER_CATEGORY:
        raise RuntimeError(
            f"{path}: expected {EXPECTED_TASKS_PER_CATEGORY} rows, "
            f"found {len(manifest_rows)}"
        )

    rows = []

    for source in manifest_rows:
        task_id = source["task_id"]

        if source.get("ablation_variant") != category:
            raise RuntimeError(
                f"{path}:{task_id}: ablation_variant is "
                f"{source.get('ablation_variant')!r}, expected {category!r}"
            )

        if source.get("evaluation_target") != EVALUATION_TARGET:
            raise RuntimeError(
                f"{path}:{task_id}: evaluation_target is "
                f"{source.get('evaluation_target')!r}, expected "
                f"{EVALUATION_TARGET!r}"
            )

        prompt_path = Path(source["final_prompt_path"])
        masked_path = Path(source["masked_path_absolute"])
        tests_path = Path(source["tests_path_absolute"])
        ablated_code_path = Path(source["ablated_visible_code_path"])

        # The anti-confound assertion: the executed program is never the
        # ablated context file, and never lives inside the ablation dataset.
        if masked_path == ablated_code_path:
            raise RuntimeError(
                f"{task_id}: evaluation target equals the ablated context file"
            )

        if ABLATION_ROOT in masked_path.parents:
            raise RuntimeError(
                f"{task_id}: evaluation target {masked_path} lies inside the "
                "ablation dataset; it must be the original benchmark file"
            )

        if verify:
            if not prompt_path.exists():
                raise FileNotFoundError(f"{task_id}: missing prompt {prompt_path}")

            digest = sha256_file(prompt_path)
            if digest != source["ablated_full_prompt_sha256"]:
                raise RuntimeError(
                    f"{task_id}: prompt digest mismatch for {prompt_path}"
                )

            if not masked_path.exists():
                raise FileNotFoundError(
                    f"{task_id}: missing evaluation target {masked_path}"
                )

            mask_count = safe_read(masked_path).count("[MASK]")
            if mask_count != 1:
                raise RuntimeError(
                    f"{task_id}: {masked_path} contains {mask_count} [MASK] "
                    "placeholders, expected exactly 1"
                )

            if not tests_path.exists():
                raise FileNotFoundError(
                    f"{task_id}: missing tests {tests_path}"
                )

            if verify_tests:
                test_count = len(load_tests(tests_path))
                if test_count != EXPECTED_TESTS_PER_TASK:
                    raise RuntimeError(
                        f"{task_id}: {tests_path} has {test_count} tests, "
                        f"expected {EXPECTED_TESTS_PER_TASK}"
                    )

        rows.append(
            {
                "task_id": task_id,
                "problem_id": source.get("problem_id"),
                "node_type": source.get("node_type"),
                "parent_node_type": source.get("parent_node_type"),
                "mask_position_bin": normalize_position_bin(
                    source.get("mask_position_bin"), task_id
                ),
                "mask_position_bin_original": source.get("mask_position_bin"),
                "ablation_variant": category,
                "ablation_category_number": source.get(
                    "ablation_category_number"
                ),
                "ablation_category_removed": source.get(
                    "ablation_category_removed"
                ),
                # what the model reads
                "final_prompt_path": str(prompt_path),
                "prompt_sha256": source["ablated_full_prompt_sha256"],
                # what is executed -- the ORIGINAL benchmark files
                "masked_path": str(masked_path),
                "tests_path": str(tests_path),
                "evaluation_target": EVALUATION_TARGET,
                # provenance only, never executed
                "ablated_visible_code_path": str(ablated_code_path),
                "ablated_visible_code_sha256": source.get(
                    "ablated_visible_code_sha256"
                ),
                "baseline_full_prompt_sha256": source.get(
                    "baseline_full_prompt_sha256"
                ),
                "source_manifest": str(manifest_path(category)),
            }
        )

    return rows


def build_all_run_rows(config, verify=True, verify_tests=True):
    """Every (category, task) run row for one model: 11 x 309 = 3399."""
    rows = []

    for category in categories(config):
        rows.extend(
            build_run_rows(category, verify=verify, verify_tests=verify_tests)
        )

    if len(rows) != len(categories(config)) * EXPECTED_TASKS_PER_CATEGORY:  # selected sets x N
        raise RuntimeError(
            f"expected {EXPECTED_VARIANTS} run rows, built {len(rows)}"
        )

    return rows


def generation_dir(config, category=None):
    base = Path(config["output"]["generation_dir"])
    return base if category is None else base / category


def evaluation_dir(config, category=None):
    base = Path(config["output"]["evaluation_dir"])
    return base if category is None else base / category


def resolve_categories(config, selection):
    """Map a --categories value ('all', or a comma list) to category names."""
    available = categories(config)

    if selection in (None, "", "all"):
        return available

    chosen = []

    for token in selection.split(","):
        token = token.strip()
        if not token:
            continue

        matches = [c for c in available if c == token or c.startswith(token + "_")]

        if len(matches) != 1:
            raise ValueError(
                f"category selector {token!r} matched {matches or 'nothing'}; "
                f"available: {available}"
            )

        chosen.append(matches[0])

    if not chosen:
        raise ValueError(f"no categories selected from {selection!r}")

    return chosen
