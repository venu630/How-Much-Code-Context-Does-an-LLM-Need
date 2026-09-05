#!/usr/bin/env python3
"""
STAGE 4a -- build this experiment's Qwen configuration.

NEW script. The configuration is NOT hand-written: every generation, extraction
and evaluation parameter is COPIED VERBATIM out of the frozen single-category
ablation config, whose SHA-256 is verified against the Stage 0 provenance record
before anything is read from it. Hand-typing these values is exactly the failure
mode this experiment must avoid, so the only literals here are structural.

It also performs a LIVE preflight of the Ollama endpoint (read-only /api/tags
and /api/show) and records the served digest, parameter size and quantization,
so "Qwen3-Coder-Next Q8_0 and nothing else" is evidenced rather than assumed.
No generation request is made.
"""
import hashlib
import json
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
NEW = DA / "qwen_random_pair20"

ABL_CFG = DA / "ablation_dataset/rq1_final56_ablation_execution_v1/configs/qwen_final56_ablation.json"
TOK_CFG = DA / "ablation_dataset/token_counts_v1/configs/qwen_tokenizer.json"
KIT_CFG = DA / "common_solved_kit/configs/qwen.json"
MANIFEST = DA / "common_solved_kit/dataset/manifest.jsonl"
OWNERSHIP_IMPL = DA / "ablation_dataset/scripts/final56_ownership_v2.py"
OWNERSHIP_SPANS = DA / "ablation_dataset/ownership/baseline_ownership.jsonl"
TOKEN_AUDIT = DA / "qwen_combination_error_calibration/audits/stage5_token_baseline_audit_v1.json"

STAGE0 = NEW / "source_provenance/stage0_source_provenance_v1.json"
OUT = NEW / "configs/qwen_pair_experiment_v1.json"

EXPERIMENT = "qwen_random_pair20"
MODEL_ID = "qwen3-coder-next:q8_0"


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    problems = []

    # ---- verify every source against the Stage 0 record --------------------
    stage0 = {it["exact_path"]: it["sha256"] for it in json.load(STAGE0.open())["items"]}
    for p in (ABL_CFG, TOK_CFG, KIT_CFG, MANIFEST, OWNERSHIP_IMPL, OWNERSHIP_SPANS, TOKEN_AUDIT):
        actual = sha256_file(p)
        recorded = stage0.get(str(p))
        if recorded is None:
            problems.append("%s is not covered by the Stage 0 provenance record" % p)
        elif recorded != actual:
            problems.append("%s changed since Stage 0: recorded=%s actual=%s"
                            % (p, recorded, actual))
    if problems:
        for m in problems:
            print("STOP: %s" % m)
        return 1

    abl = json.load(ABL_CFG.open())
    tok = json.load(TOK_CFG.open())
    tokaudit = json.load(TOKEN_AUDIT.open())

    # ---- sanity: the frozen config really is Qwen Q8_0 ---------------------
    if abl["model_identifier"] != MODEL_ID:
        problems.append("frozen config model_identifier is %r" % abl["model_identifier"])
    if abl.get("quantization") != "Q8_0":
        problems.append("frozen config quantization is %r" % abl.get("quantization"))

    # ---- live endpoint preflight (read-only) -------------------------------
    endpoint = abl["api_endpoint"]
    host = endpoint.split("/api/")[0]
    observed = {}
    try:
        with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:
            tags = json.load(r)
        match = [m for m in tags.get("models", []) if m["name"] == MODEL_ID]
        if not match:
            problems.append("%s is not served at %s" % (MODEL_ID, host))
        else:
            m = match[0]
            det = m.get("details") or {}
            observed = {
                "name": m["name"],
                "digest": m.get("digest"),
                "size_bytes": m.get("size"),
                "parameter_size": det.get("parameter_size"),
                "quantization_level": det.get("quantization_level"),
                "family": det.get("family"),
            }
            if det.get("quantization_level") != "Q8_0":
                problems.append("served quantization_level is %r, expected Q8_0"
                                % det.get("quantization_level"))
        req = urllib.request.Request(
            host + "/api/show", data=json.dumps({"model": MODEL_ID}).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=60) as r:
            show = json.load(r)
        observed["show_details"] = show.get("details")
        observed["show_parameters"] = show.get("parameters")
    except Exception as exc:
        problems.append("endpoint preflight failed: %r" % exc)

    # ---- assemble ----------------------------------------------------------
    n_tasks = sum(1 for l in MANIFEST.open() if l.strip())

    cfg = {
        "experiment": EXPERIMENT,
        "experiment_version": "v1",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "experiment_kind": ("random 20% sample of the 55 two-category ablation pairs; "
                            "descriptive measurement of actual pair error, actual Qwen "
                            "token reduction and the implied beta_S at combination size 2"),
        "model_scope_note": ("Qwen3-Coder-Next Q8_0 ONLY. Claude, GPT and GLM are out of "
                             "scope and must not be executed."),
        "out_of_scope": ["triples and higher-order combinations", "surrogate fitting",
                         "beta regression", "Pareto frontier", "TMEB", "EMTT", "MILP",
                         "brute-force optimisation", "adaptive calibration"],

        "parameters_recovered_from": {
            "qwen_generation_and_evaluation": str(ABL_CFG),
            "qwen_generation_and_evaluation_sha256": sha256_file(ABL_CFG),
            "qwen_tokenizer": str(TOK_CFG),
            "qwen_tokenizer_sha256": sha256_file(TOK_CFG),
            "baseline_model_config": str(KIT_CFG),
            "baseline_model_config_sha256": sha256_file(KIT_CFG),
            "recovery_rule": ("every generation, extraction and evaluation parameter is "
                              "copied verbatim from the latest validated Qwen "
                              "single-category ablation configuration; none is guessed, "
                              "none is altered, none is typed by hand"),
        },

        "model": {
            "model_identifier": abl["model_identifier"],
            "model_label": "Qwen3-Coder-Next Q8_0",
            "quantization": abl["quantization"],
            "model_version_tag": abl.get("model_version_tag"),
            "api_provider": abl["api_provider"],
            "api_endpoint": abl["api_endpoint"],
            "client_library": abl["client_library"],
            "client_library_version": abl.get("client_library_version"),
            "server_environment": abl["server_environment"],
            "ollama_observed": observed,
            "endpoint_verified_live_at": datetime.now(timezone.utc).isoformat(),
        },

        # verbatim copies -- do not edit these four blocks by hand
        "generation_parameters": abl["generation_parameters"],
        "max_output_tokens": abl["max_output_tokens"],
        "api_timeout_seconds": abl["api_timeout_seconds"],
        "retry_policy": abl["retry_policy"],
        "concurrency": abl["concurrency"],
        "execution_mode": abl["execution_mode"],
        "sleep_seconds_between_tasks": abl.get("sleep_seconds_between_tasks"),
        "resume_behavior": abl["resume_behavior"],
        "prompt": abl["prompt"],
        "completion_extraction": abl["completion_extraction"],
        "evaluation": abl.get("evaluation"),

        "tokenizer": dict(tok, baseline_total_corrected=tokaudit["baseline_tokens_corrected"]),
        "token_baseline": {
            "released_basis": "common_solved_kit/dataset/tasks/<task>/masked.py",
            "released_total": tokaudit["baseline_tokens_released"],
            "corrected_basis": "fenced Python context inside the baseline prompt",
            "corrected_total": tokaudit["baseline_tokens_corrected"],
            "offset_tokens": tokaudit["offset_tokens"],
            "basis_used_by_this_experiment": "corrected (prompt-visible)",
            "reason": ("the model reads the fenced Python context, so the reduction it "
                       "actually experiences must be measured against that same text; "
                       "the released masked.py basis inflates every t_i by a constant 52"),
            "recomputed_independently_in_stage_5": True,
        },

        "dataset": {
            "benchmark_root": str(DA / "common_solved_kit/dataset"),
            "manifest": str(MANIFEST),
            "manifest_sha256": sha256_file(MANIFEST),
            "tasks_root": str(DA / "common_solved_kit/dataset/tasks"),
            "baseline_prompts_root": str(DA / "common_solved_kit/prompts"),
            "task_count": n_tasks,
            "selection_rule": "5/5 on all four baseline models",
            "qwen_baseline_correct": n_tasks,
            "qwen_baseline_accuracy_percent": 100.0,
            "qwen_baseline_error_pp": 0.0,
            "read_only": True,
        },

        "pair_construction": {
            "rule": ("the visible ablated source for a pair {i,j} is built in ONE pass from "
                     "the ORIGINAL baseline visible program using the union of the frozen "
                     "per-category edit plans for i and j"),
            "forbidden": ("sequential application -- loading the category-i output and then "
                          "applying category j to it"),
            "composition_rule": "option_a_inner_reapplied_into_preserved",
            "ownership_implementation": str(OWNERSHIP_IMPL),
            "ownership_implementation_sha256": sha256_file(OWNERSHIP_IMPL),
            "frozen_ownership_spans": str(OWNERSHIP_SPANS),
            "frozen_ownership_spans_sha256": sha256_file(OWNERSHIP_SPANS),
            "order_independence_required": True,
            "category_definitions_redesigned": False,
            "ownership_scheme_recomputed": False,
        },

        "evaluation_target_rule": {
            "model_sees": "pairwise-ablated visible prompt",
            "executed_program": ("ORIGINAL 56-task masked.py with the model completion "
                                 "spliced at [MASK]"),
            "tests": "ORIGINAL tests.json, five tests",
            "task_correct_iff": "5 of 5 tests pass",
            "pair_ablated_file_is_never_executed": True,
        },

        "error_definition": {
            "unit": "task-level percentage points of 5/5 failure",
            "formula": "E_actual(S) = 100 * (1 - correct(S)/56)",
            "baseline_error_pp": 0.0,
            "resolution_pp_per_task": 100.0 / n_tasks,
            "atomic_error_formula": "e_i = 100 * (1 - correct_i/56)",
            "primary_metric_is_not": "failed individual tests / 280",
        },

        "beta_definition": {
            "m_S": "min(e_i, e_j)",
            "d_S": "e_i + e_j - m_S  (== max(e_i, e_j) for |S| = 2)",
            "beta_S": "(E_actual(S) - m_S) / d_S",
            "beta_undefined_when": "d_S == 0 (recorded as beta_defined=false; never imputed)",
            "no_clipping_applied": True,
            "negative_beta_preserved": True,
            "minimum_anchor_is_a_testable_assumption_not_a_law": True,
        },

        "sampling": {
            "population_pairs": 55,
            "sample_pairs": 11,
            "random_seed": 42,
            "rng": "python_random.Random",
            "sampling_method": "random.sample",
            "frozen_manifest": str(NEW / "manifests/random_11_pairs_seed42.csv"),
            "frozen_manifest_sha256": sha256_file(NEW / "manifests/random_11_pairs_seed42.csv"),
        },

        "expected_units": {
            "pairs": 11,
            "tasks_per_pair": n_tasks,
            "pair_task_variants": 11 * n_tasks,
            "generation_units": 11 * n_tasks,
        },

        "output_root": str(NEW),
        "source_repositories_read_only": [
            str(DA / "common_solved_kit"),
            str(DA / "ablation_dataset"),
            str(DA / "dataset"),
            str(DA / "qwen_combination_error_calibration"),
        ],
    }

    if problems:
        print("STOP -- preflight problems:")
        for m in problems:
            print("  ! %s" % m)
        return 1

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(cfg, indent=2) + "\n")

    print("model           : %s (%s)" % (cfg["model"]["model_identifier"], cfg["model"]["quantization"]))
    print("endpoint        : %s" % cfg["model"]["api_endpoint"])
    print("served digest   : %s" % (observed.get("digest") or "")[:32])
    print("served params   : %s  quant %s" % (observed.get("parameter_size"),
                                              observed.get("quantization_level")))
    gp = cfg["generation_parameters"]
    print("generation      : " + "  ".join(
        "%s=%s" % (k, gp[k]["sent"]) for k in
        ("temperature", "seed", "top_k", "top_p", "num_ctx", "num_predict")))
    print("think/reasoning : %s / %s (supported: %s / %s)"
          % (gp["think"]["sent"], gp["reasoning"]["sent"],
             gp["think"]["supported"], gp["reasoning"]["supported"]))
    print("timeout         : %ss   retries: %s" % (cfg["api_timeout_seconds"], cfg["retry_policy"]))
    print("tokenizer       : %s rev %s" % (cfg["tokenizer"]["identifier"], cfg["tokenizer"]["revision"]))
    print("token baseline  : corrected %s (released %s, offset %s)"
          % (cfg["token_baseline"]["corrected_total"], cfg["token_baseline"]["released_total"],
             cfg["token_baseline"]["offset_tokens"]))
    print("tasks           : %d   expected generation units: %d"
          % (n_tasks, cfg["expected_units"]["generation_units"]))
    print()
    print("wrote %s" % OUT)
    print("sha256 %s" % sha256_file(OUT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
