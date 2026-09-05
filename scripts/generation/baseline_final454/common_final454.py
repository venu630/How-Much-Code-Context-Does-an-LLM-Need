"""
Shared infrastructure for the final-454 four-model baseline.

This module contains ONLY plumbing: configuration loading, manifest and test
file reading, path resolution and secret loading.

It deliberately contains NO completion-extraction or evaluation logic. Those
remain model specific and are carried over verbatim from the final-198
implementation into the per-model extractor modules
(51a/52a/53a/54a_extract_*_final454.py).
"""

import json
import os
import re
from pathlib import Path

PROJECT_ROOT = Path("/ourdisk/hpc/synergy/research6302/dont_archive/dataset")

CONFIG_DIR = PROJECT_ROOT / "configs"
SECRETS_DIR = CONFIG_DIR / "secrets"

BENCHMARK_ROOT = (
    PROJECT_ROOT / "data/final_benchmark/new_5M_maskcovered_dataset"
)

BENCHMARK_MANIFEST = BENCHMARK_ROOT / "manifest.jsonl"

PROMPT_ROOT = PROJECT_ROOT / "experiments/final454_prompts"

PREPARED_MANIFEST = PROMPT_ROOT / "manifest_final454_with_prompts.jsonl"
PILOT_MANIFEST = PROMPT_ROOT / "manifest_final454_pilot6.jsonl"

EXPECTED_TASK_COUNT = 454
EXPECTED_TESTS_PER_TASK = 5

CONFIG_FILES = {
    "qwen": CONFIG_DIR / "qwen_final454_baseline.json",
    "claude": CONFIG_DIR / "claude_final454_baseline.json",
    "gpt": CONFIG_DIR / "gpt_final454_baseline.json",
    "glm": CONFIG_DIR / "glm_final454_baseline.json",
}


def safe_read(path) -> str:
    """Read text, falling back to latin-1 for the few non-UTF-8 sources."""
    try:
        return Path(path).read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return Path(path).read_text(encoding="latin-1", errors="replace")


def read_jsonl(path):
    rows = []

    with Path(path).open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()
            if not line:
                continue

            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise RuntimeError(
                    f"Invalid JSON in {path}, line {line_number}: {exc}"
                ) from exc

    return rows


def write_jsonl(path, rows):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        for row in rows:
            file.write(
                json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n"
            )


def load_config(model_family):
    """Load a configs/<family>_final454_baseline.json file."""
    if model_family not in CONFIG_FILES:
        raise ValueError(
            f"Unknown model family {model_family!r}; "
            f"expected one of {sorted(CONFIG_FILES)}"
        )

    config_path = CONFIG_FILES[model_family]

    if not config_path.exists():
        raise FileNotFoundError(
            f"Missing configuration file: {config_path}"
        )

    config = json.loads(config_path.read_text(encoding="utf-8"))

    if config.get("experiment") != "final454_baseline":
        raise RuntimeError(
            f"{config_path}: unexpected experiment "
            f"{config.get('experiment')!r}"
        )

    if config.get("model_family") != model_family:
        raise RuntimeError(
            f"{config_path}: model_family is "
            f"{config.get('model_family')!r}, expected {model_family!r}"
        )

    config["_config_path"] = str(config_path)
    return config


def sent_value(config, parameter_name):
    """
    Return the value that was actually sent to the model for a parameter.

    The configuration records every parameter as a
    requested / supported / sent triple. Only the 'sent' value is ever
    transmitted, so unsupported and deliberately-omitted parameters both
    resolve to None and are dropped from the request payload.
    """
    parameters = config.get("generation_parameters", {})

    if parameter_name not in parameters:
        raise KeyError(
            f"{config['_config_path']}: no generation parameter "
            f"{parameter_name!r}"
        )

    return parameters[parameter_name]["sent"]


def load_secret_env(env_path, required_vars):
    """
    Load 'export KEY=VALUE' lines from a secret file into os.environ.

    An existing environment variable always wins, so an operator can override
    a secret file without editing it. Values are never printed or logged.
    """
    env_path = Path(env_path)

    if not env_path.exists():
        raise FileNotFoundError(
            f"Secret file not found: {env_path}. "
            "Ask the principal investigator for the credential."
        )

    for line in env_path.read_text(encoding="utf-8").splitlines():
        match = re.match(r"\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)=(.*)", line)

        if not match:
            continue

        key = match.group(1)
        value = match.group(2).strip().strip('"').strip("'")

        if key not in os.environ or not os.environ[key]:
            os.environ[key] = value

    missing = [name for name in required_vars if not os.environ.get(name)]

    if missing:
        raise RuntimeError(
            f"Missing credentials after loading {env_path}: {missing}. "
            "Ask the principal investigator for the credential."
        )

    return {name: "configured" for name in required_vars}


def resolve_benchmark_path(value, benchmark_root=BENCHMARK_ROOT):
    """Resolve a manifest path that is relative to the benchmark root."""
    if value is None:
        return None

    path = Path(str(value))

    if path.is_absolute():
        return path

    return Path(benchmark_root) / path


def load_tests(tests_path):
    """
    Read a final-454 tests.json and return the list the evaluator expects.

    Compatibility note, final-198 to final-454:

      final-198  tests.json was a bare JSON list and the stdin key was
                 'input'.
      final-454  tests.json is an object {task_id, test_count, tests: [...]}
                 and the stdin key is 'stdin'.

    Normalising here keeps evaluate_variant, which reads t['input'] and
    t['expected_output'], byte-identical to the final-198 implementation.
    Renaming the key at the boundary rather than inside the evaluator is what
    makes the reused evaluation logic verbatim rather than merely similar.
    """
    tests_path = Path(tests_path)
    payload = json.loads(tests_path.read_text(encoding="utf-8"))

    if isinstance(payload, list):
        raw_tests = payload
    elif isinstance(payload, dict):
        raw_tests = payload.get("tests")
    else:
        raise RuntimeError(
            f"{tests_path}: unexpected tests.json type {type(payload)}"
        )

    if not isinstance(raw_tests, list):
        raise RuntimeError(f"{tests_path}: tests payload is not a list")

    tests = []

    for index, test in enumerate(raw_tests, start=1):
        if not isinstance(test, dict):
            raise RuntimeError(
                f"{tests_path}: test {index} is not an object"
            )

        if "stdin" in test:
            stdin_text = test["stdin"]
        elif "input" in test:
            stdin_text = test["input"]
        else:
            raise RuntimeError(
                f"{tests_path}: test {index} has neither stdin nor input"
            )

        if "expected_output" not in test:
            raise RuntimeError(
                f"{tests_path}: test {index} has no expected_output"
            )

        tests.append(
            {
                "test_id": test.get("test_id", f"t{index}"),
                "input": stdin_text,
                "expected_output": test["expected_output"],
                "mask_covering": test.get("mask_covering"),
            }
        )

    return tests


# Canonical mask position labels, carried over from
# 30_prepare_qwen_final198.py. The final-454 manifest uses the *_third form.
POSITION_NORMALIZATION = {
    "first": "first",
    "first_third": "first",
    "mid": "mid",
    "middle": "mid",
    "mid_third": "mid",
    "middle_third": "mid",
    "last": "last",
    "last_third": "last",
}


def normalize_position_bin(value, task_id):
    if value not in POSITION_NORMALIZATION:
        raise RuntimeError(
            f"{task_id}: unexpected mask position {value!r}"
        )

    return POSITION_NORMALIZATION[value]
