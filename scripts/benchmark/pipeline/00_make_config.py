#!/usr/bin/env python3
"""
Stage 0: build pipeline_config.json for the new Python FIM benchmark.

READ-ONLY with respect to:
  - /ourdisk/.../PaperA_CodeNet_Completion   (raw corpus tarball)
  - /ourdisk/.../old_dataset_198             (previous dataset + scripts)

Writes ONLY into /ourdisk/.../dataset/
"""
import hashlib
import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

BASE = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
DATASET = BASE / "dataset"
CORPUS_TAR = BASE / "PaperA_CodeNet_Completion" / "raw" / "Project_CodeNet.tar.gz"
OLD_DATASET = BASE / "old_dataset_198"
FINAL = DATASET / "data" / "final_benchmark" / "new_5M_maskcovered_dataset"

MODEL_TAG = "glm-4.7-flash:q8_0"


def sh(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        return r.stdout.strip()
    except Exception as exc:  # noqa: BLE001
        return f"ERROR: {exc}"


def ollama_model_record(tag):
    """Pull exact tag/quantization/digest from the local Ollama daemon."""
    raw = sh(["curl", "-s", "http://localhost:11434/api/tags"])
    try:
        models = json.loads(raw).get("models", [])
    except Exception:  # noqa: BLE001
        return {"tag": tag, "found": False, "error": "could not parse /api/tags"}
    for m in models:
        if m.get("name") == tag:
            d = m.get("details", {})
            return {
                "tag": m["name"],
                "found": True,
                "digest": m.get("digest"),
                "size_bytes": m.get("size"),
                "quantization": d.get("quantization_level"),
                "parameter_size": d.get("parameter_size"),
                "family": d.get("family"),
                "format": d.get("format"),
                "modified_at": m.get("modified_at"),
            }
    return {"tag": tag, "found": False,
            "available": [m.get("name") for m in models]}


def file_stat(p):
    if not p.exists():
        return {"path": str(p), "exists": False}
    st = p.stat()
    return {"path": str(p), "exists": True, "size_bytes": st.st_size,
            "mtime_utc": datetime.fromtimestamp(st.st_mtime, timezone.utc).isoformat()}


def pkg_versions():
    import importlib.metadata as md
    out = {}
    for n in ["requests", "tqdm", "numpy", "pandas", "psutil", "regex",
              "coverage", "ollama", "orjson"]:
        try:
            out[n] = md.version(n)
        except Exception:  # noqa: BLE001
            out[n] = None
    return out


config = {
    "config_version": 1,
    "created_utc": datetime.now(timezone.utc).isoformat(),
    "project": "PaperA new Python fill-in-the-middle benchmark (mask-covered)",

    "random_seed": 42,

    "paths": {
        "raw_corpus_tarball": str(CORPUS_TAR),
        "raw_corpus_root_dir": str(BASE / "PaperA_CodeNet_Completion"),
        "raw_corpus_access_mode": "stream_from_tar_read_only",
        "corpus_extracted_to_disk": False,
        "dataset_workspace": str(DATASET),
        "final_dataset_dir": str(FINAL),
        "intermediate_manifests_dir": str(FINAL / "intermediate_manifests"),
        "reports_dir": str(FINAL / "reports"),
        "logs_dir": str(FINAL / "logs"),
        "old_reference_dataset": str(OLD_DATASET),
        "old_reference_dataset_mode": "READ_ONLY",
    },

    "filters": {
        "loc_min": 100,
        "loc_max": 700,
        "loc_definition": "physical source lines incl. code, comments, blank lines",
        "mask_min_lines": 10,
        "mask_max_lines": 20,
        "mask_line_count_formula": "end_lineno - lineno + 1",
        "allowed_mask_node_types": ["If", "For", "While"],
        "required_categories": [
            "import_statements",
            "global_declarations",
            "function_class_signatures",
            "conditional_headers",
            "loop_headers",
            "io_statements",
            "return_control_transfer",
            "assignment_expression_operations",
            "comments",
            "blank_lines",
            "whitespace_formatting",
        ],
        "categories_required_in_original": True,
        "categories_required_in_masked": True,
    },

    "mask_position_bins": {
        "formula": "mask_midpoint = (start_line + end_line) / 2; "
                   "relative_position = mask_midpoint / total_source_LOC",
        "first_third": "0 <= rel < 1/3",
        "middle_third": "1/3 <= rel < 2/3",
        "last_third": "2/3 <= rel <= 1",
    },

    "tests": {
        "tests_per_task": 5,
        "execution_timeout_seconds": 10,
        "output_stability_repetitions": 3,
        "max_generation_rounds": 5,
        "min_mask_covering_tests": 1,
        "require_exit_code_zero": True,
        "require_nonempty_stdout": True,
        "expected_output_source": "fresh_execution_of_original_py",
        "llm_may_generate": "stdin_candidate_inputs_only",
        "llm_may_not_generate": "expected_outputs",
        "dedup_rule": "exact_stdin_string_deduplication",
        "normalize_before_stability_compare": False,
    },

    "execution_safety": {
        "use_subprocess": True,
        "shell_true_forbidden": True,
        "isolated_temp_cwd": True,
        "kill_process_group_on_timeout": True,
        "sanitize_environment": True,
        "max_stdout_bytes": 1048576,
        "max_stderr_bytes": 262144,
        "never_execute_inside_raw_corpus": True,
        "rlimits_probe_pending_stage8": True,
    },

    "model": {
        "role_test_input_generation": MODEL_TAG,
        "role_description_generation": MODEL_TAG,
        "record": ollama_model_record(MODEL_TAG),
        "ollama_version": sh(["ollama", "--version"]),
        "ollama_endpoint": "http://localhost:11434",
    },

    "environment": {
        "hostname": platform.node(),
        "os": sh(["bash", "-lc", "grep PRETTY_NAME /etc/os-release | cut -d= -f2-"]).strip('"'),
        "kernel": platform.release(),
        "machine": platform.machine(),
        "python_version": platform.python_version(),
        "python_executable": sys.executable,
        "python_build": platform.python_build(),
        "cpu_count": sh(["nproc"]),
        "packages": pkg_versions(),
    },

    "reproducibility": {
        "deterministic_sorting": True,
        "stable_tie_breaking": "sha256(source_id) lexicographic",
        "traversal_order_independent": True,
        "hashing": "sha256",
    },

    "corpus_reference": file_stat(CORPUS_TAR),

    "config_change_log": [],

    "notes": [
        "Raw corpus is a single gzip tarball; Python files are STREAMED from it. "
        "The corpus is never extracted and never modified.",
        "old_dataset_198 and PaperA_CodeNet_Completion are writable by this UID; "
        "read-only status is enforced by pipeline policy, not by filesystem permissions.",
        "The pre-existing `ollama serve` process writes its access log to "
        "old_dataset_198/ollama_rq2_qwen.log. Ollama API calls made by this pipeline "
        "append lines to that server log. No research artifact is modified.",
        "`coverage` is not installed in the venv; mask-coverage will use the Python "
        "stdlib tracing facility (sys.settrace / sys.monitoring) so no package "
        "installation is required.",
    ],
}

DATASET.mkdir(parents=True, exist_ok=True)
out = DATASET / "pipeline_config.json"
text = json.dumps(config, indent=2, sort_keys=False) + "\n"
out.write_text(text)

# also copy into the final dataset dir so the released dataset is self-describing
(FINAL / "pipeline_config.json").write_text(text)

print("WROTE:", out)
print("WROTE:", FINAL / "pipeline_config.json")
print("config_sha256:", hashlib.sha256(text.encode()).hexdigest())
print()
print("MODEL RECORD:")
print(json.dumps(config["model"]["record"], indent=2))
