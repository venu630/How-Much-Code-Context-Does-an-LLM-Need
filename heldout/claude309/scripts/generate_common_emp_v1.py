#!/usr/bin/env python3
# PORTED 2026-11-29 for heldout_claude309_v1 (held-out validation, claude: H=214 problems of the own solved set outside the common 95) from <SERVER_ROOT>/empirical_bench_claude309_v1/scripts/generate_common_emp_v1.py; substitutions in PORT_LOG.json.
# PORTED 2026-11-21 for heldout_claude309_v1 (per-model empirical validation, claude N=309) from <SERVER_ROOT>/ablation_dataset_bench_claude309/rq1_bench_claude309_ablation_execution_v1/scripts/generate_common_v1.py; substitutions in PORT_LOG.json.
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/generate_common_v1.py by build_model_study_bench.py (execution)
# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/generate_common_v1.py onto the 309-task bench_claude309 ablation
# by port_exec_bench_claude309.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.
# PORTED 2026-10-28 from rq1_final56_ablation_execution_v1/scripts/generate_common_v1.py onto the
# 309-task final_dataset ablation by port_exec_scripts_bench_claude309.py; mechanical
# path/count substitutions only, see PORT_LOG.json.
"""
Shared generation driver for rq1_bench_claude309_ablation_execution_v1.

LINEAGE
  new     : rq1_bench_claude309_ablation_execution_v1/scripts/generate_common_v1.py
  derived : common_solved_kit/scripts/generate_qwen.py
            common_solved_kit/scripts/generate_claude.py
            common_solved_kit/scripts/generate_gpt.py
            common_solved_kit/scripts/generate_glm.py

  changes :
    1. The four kit generators are IMPORTED, not copied. Every request payload
       is built by the kit's own verbatim call_ollama / call_claude /
       call_openai / call_glm function, so an ablation request is constructed
       by the same code that produced the reported baseline. Before any call
       the kit module's CONFIG global is rebound to this experiment's config,
       whose generation parameters were verified byte-identical to the kit's;
       this keeps the ablation config authoritative without editing the kit.
       Only call_* and verify_model_available are ever invoked from the kit
       modules. Their RAW_DIR / RAW_INDEX globals are computed at import and
       are never used, so no kit output path is touched.
    2. The unit of work is (category, task_id) rather than task_id, and output
       lands under <generation_dir>/<category>/<task_id>/.
    3. The per-category index.jsonl is opened in APPEND mode. The kit opened
       its index with mode 'w' once per invocation, which is correct for a
       single full pass but discards the record of earlier passes on resume.
       Durable resume state is unchanged: the per-task raw_completion.txt and
       generation_metadata.json pair.
    4. Qwen gains the served-model preflight that the kit implements for GLM
       only (generate_glm.verify_model_available, reused verbatim). This is an
       additive abort-on-mismatch check required for local models; it sends no
       generation request and alters no decoding parameter.

  unchanged: decoding parameters, request structure, retry policy (none at
             script level; SDK implicit retries preserved), sequential
             execution with concurrency 1, sleep 0.0, and the resume rule
             (skip when both output files exist unless --force).

This module never imports the evaluator, never reads tests.json, and never
executes a benchmark program. Generation and evaluation stay separate.
"""

import argparse
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import empirical_kit_v1 as ak


def now_iso():
    return datetime.now(timezone.utc).isoformat()


# --------------------------------------------------------------------------
# Per-family adapters. Each returns (call_fn, request_args, preflight_fn).
# request_args carries only values taken from this experiment's config.
# --------------------------------------------------------------------------

def _qwen_adapter(config, opts):
    """v2_nocache: the request goes to a directly launched llama-server (same binary, blob, flags and
    environment as Ollama's runner; prompt cache off). Request construction lives in
    llamaserver_client_v2.call_llamaserver; the Namespace fields are unchanged so request_parameters()
    records the same six decoding values as run 1."""
    import llamaserver_client_v2 as ls

    args = argparse.Namespace(
        model=config["model_identifier"],
        ollama_api_url=config["api_endpoint"],
        temperature=ak.sent_value(config, "temperature"),
        seed=ak.sent_value(config, "seed"),
        top_k=ak.sent_value(config, "top_k"),
        top_p=ak.sent_value(config, "top_p"),
        num_predict=ak.sent_value(config, "num_predict"),
        num_ctx=ak.sent_value(config, "num_ctx"),
        api_timeout=config["api_timeout_seconds"],
    )

    def preflight():
        return ls.preflight(config)

    def call(prompt):
        return ls.call_llamaserver(prompt, args)

    return call, args, preflight


def _glm_adapter(config, opts):
    """v2_nocache_glm: the request goes to a directly launched llama-server (same binary, blob, flags and
    environment as Ollama's runner; prompt cache off) through llamaserver_client_glm_v2. The Namespace
    fields are unchanged so request_parameters() records the same six decoding values as run 1."""
    import llamaserver_client_glm_v2 as ls

    args = argparse.Namespace(
        model=config["model_identifier"],
        ollama_api_url=config["api_endpoint"],
        temperature=ak.sent_value(config, "temperature"),
        seed=ak.sent_value(config, "seed"),
        top_k=ak.sent_value(config, "top_k"),
        top_p=ak.sent_value(config, "top_p"),
        num_predict=ak.sent_value(config, "num_predict"),
        num_ctx=ak.sent_value(config, "num_ctx"),
        api_timeout=config["api_timeout_seconds"],
    )

    def preflight():
        return ls.preflight(config)

    def call(prompt):
        return ls.call_llamaserver(prompt, args)

    return call, args, preflight


def _claude_adapter(config, opts):
    module = ak.load_kit_module("generate_claude.py", "kit_generate_claude")
    module.CONFIG = config

    credentials = config["credentials"]
    env_file = opts.env_file or credentials["secret_file"]
    status = ak.load_secret_env(env_file, [credentials["env_var"]])

    resolved = os.environ.get(
        credentials["model_env_var"], config["model_identifier"]
    )

    if resolved != config["model_identifier"]:
        raise RuntimeError(
            f"Model mismatch: resolved {resolved!r} but the configuration "
            f"names {config['model_identifier']!r}. Silent model substitution "
            "is not permitted."
        )

    args = argparse.Namespace(
        model=config["model_identifier"],
        temperature=ak.sent_value(config, "temperature"),
        max_tokens=ak.sent_value(config, "max_tokens"),
    )

    client = module.Anthropic(api_key=os.environ[credentials["env_var"]])

    def preflight():
        return {
            "credential": f"{credentials['env_var']}="
                          f"{status[credentials['env_var']]}",
            "model_env_var_resolved": resolved,
        }

    def call(prompt):
        return module.call_claude(client, prompt, args)

    return call, args, preflight


def _gpt_adapter(config, opts):
    module = ak.load_kit_module("generate_gpt.py", "kit_generate_gpt")
    module.CONFIG = config

    credentials = config["credentials"]
    env_file = opts.env_file or credentials["secret_file"]
    status = ak.load_secret_env(env_file, [credentials["env_var"]])

    resolved = os.environ.get(
        credentials["model_env_var"], config["model_identifier"]
    )

    if resolved != config["model_identifier"]:
        raise RuntimeError(
            f"Model mismatch: resolved {resolved!r} but the configuration "
            f"names {config['model_identifier']!r}. Silent model substitution "
            "is not permitted."
        )

    args = argparse.Namespace(
        model=config["model_identifier"],
        temperature=ak.sent_value(config, "temperature"),
        top_p=ak.sent_value(config, "top_p"),
        seed=ak.sent_value(config, "seed"),
        max_completion_tokens=ak.sent_value(config, "max_completion_tokens"),
        api_timeout=config["api_timeout_seconds"],
    )

    client = module.OpenAI()

    def preflight():
        return {
            "credential": f"{credentials['env_var']}="
                          f"{status[credentials['env_var']]}",
            "model_env_var_resolved": resolved,
        }

    def call(prompt):
        return module.call_openai(client, prompt, args)

    return call, args, preflight


ADAPTERS = {
    "qwen": _qwen_adapter,
    "claude": _claude_adapter,
    "gpt": _gpt_adapter,
    "glm": _glm_adapter,
}


# --------------------------------------------------------------------------


def request_parameters(family, args):
    """The decoding values actually transmitted, for the metadata record."""
    fields = {
        "qwen": ["temperature", "seed", "top_k", "top_p",
                 "num_ctx", "num_predict"],
        "glm": ["temperature", "seed", "top_k", "top_p",
                "num_ctx", "num_predict"],
        "claude": ["temperature", "max_tokens"],
        "gpt": ["temperature", "top_p", "seed", "max_completion_tokens"],
    }[family]

    return {name: getattr(args, name) for name in fields}


def process_one(call, row, config, family, request_args, opts):
    """
    Generate one (category, task_id) unit.

    Mirrors the kit's process_one: resume by skipping when both output files
    exist, write the raw response immediately, never retry at script level.
    """
    task_id = row["task_id"]
    category = row["ablation_variant"]

    task_dir = ak.generation_dir(config, category) / task_id
    task_dir.mkdir(parents=True, exist_ok=True)

    raw_path = task_dir / "raw_completion.txt"
    meta_path = task_dir / "generation_metadata.json"

    if raw_path.exists() and meta_path.exists() and not opts.force:
        meta = json.loads(meta_path.read_text())
        meta["status"] = "skipped_existing"
        return meta

    prompt_path = Path(row["final_prompt_path"])

    # Integrity gate: the model must receive exactly the approved, audited
    # ablated prompt. A digest mismatch aborts this unit rather than sending
    # an unverified prompt.
    digest = ak.sha256_file(prompt_path)
    if digest != row["prompt_sha256"]:
        raise RuntimeError(
            f"{task_id}/{category}: prompt digest mismatch for {prompt_path}"
        )

    prompt = ak.safe_read(prompt_path)

    raw_completion, timing_meta = call(prompt)
    raw_path.write_text(raw_completion, encoding="utf-8")

    meta = {
        "experiment": ak.EXPERIMENT,
        "task_id": task_id,
        "problem_id": row.get("problem_id"),
        "node_type": row.get("node_type"),
        "mask_position_bin": row.get("mask_position_bin"),
        "mask_position_bin_original": row.get("mask_position_bin_original"),
        "ablation_variant": category,
        "ablation_category_number": row.get("ablation_category_number"),
        "ablation_category_removed": row.get("ablation_category_removed"),
        "model_family": family,
        "model": request_args.model,
        "model_identifier": config["model_identifier"],
        "prompt_path": str(prompt_path),
        "prompt_sha256": digest,
        "raw_completion_path": str(raw_path),
        "metadata_path": str(meta_path),
        "status": "generated",
        "config_path": config["_config_path"],
        "evaluation_target": row["evaluation_target"],
        "evaluation_target_path": row["masked_path"],
        "request_parameters": request_parameters(family, request_args),
        **timing_meta,
    }

    meta_path.write_text(
        json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return meta


def select_rows(config, opts):
    chosen = ak.resolve_categories(config, opts.categories)

    rows = []

    for category in chosen:
        category_rows = ak.build_run_rows(
            category, verify=True, verify_tests=not opts.skip_test_verification
        )

        if opts.tasks:
            wanted = [t.strip() for t in opts.tasks.split(",") if t.strip()]
            known = {r["task_id"] for r in category_rows}
            unknown = [t for t in wanted if t not in known]
            if unknown:
                raise ValueError(f"unknown task ids for {category}: {unknown}")
            category_rows = [r for r in category_rows if r["task_id"] in wanted]

        if opts.limit_per_category is not None:
            category_rows = category_rows[: opts.limit_per_category]

        rows.extend(category_rows)

    return chosen, rows


def build_parser(family, config):
    parser = argparse.ArgumentParser(
        description=f"{ak.MODEL_TITLES[family]} ablation generation "
                    f"({ak.EXPERIMENT})"
    )
    parser.add_argument("--categories", default="all",
                        help="'all', or a comma list of category names or "
                             "numeric prefixes, e.g. 01,05,09")
    parser.add_argument("--tasks", default=None,
                        help="comma list of task ids to restrict to")
    parser.add_argument("--limit-per-category", type=int, default=None)
    parser.add_argument("--all", action="store_true",
                        help="required to run without a limit, mirroring the "
                             "baseline generators' safety default")
    parser.add_argument("--force", action="store_true",
                        help="regenerate units that already have a stored "
                             "response; not to be used to replace a valid "
                             "response because it scored badly")
    parser.add_argument("--sleep-seconds", type=float,
                        default=config["sleep_seconds_between_tasks"])
    parser.add_argument("--skip-test-verification", action="store_true",
                        help="skip parsing tests.json during row building; "
                             "generation never reads tests, this only skips "
                             "the resolvability check")
    parser.add_argument("--dry-run", action="store_true",
                        help="build and verify rows, run preflight, then stop "
                             "without sending any request")

    if config["credentials"].get("required"):
        parser.add_argument("--env-file", default=None,
                            help="secret file; defaults to the path in the "
                                 "config. Values are never printed.")
    else:
        parser.set_defaults(env_file=None)

    return parser


def run(family):
    config = ak.load_config(family)
    opts = build_parser(family, config).parse_args()

    if not opts.all and opts.limit_per_category is None and not opts.tasks:
        opts.limit_per_category = 1

    chosen, rows = select_rows(config, opts)

    generation_root = ak.generation_dir(config)
    generation_root.mkdir(parents=True, exist_ok=True)

    call, request_args, preflight = ADAPTERS[family](config, opts)

    print(f"experiment: {ak.EXPERIMENT}")
    print(f"config: {config['_config_path']}")
    print(f"model: {config['model_identifier']}")
    print(f"categories: {len(chosen)}  units: {len(rows)}")
    print(f"generation_root: {generation_root}")
    print(f"decoding: {request_parameters(family, request_args)}", flush=True)

    if preflight is not None:
        info = preflight()
        for key, value in info.items():
            print(f"preflight {key}: {value}")
        print(flush=True)

    if opts.dry_run:
        print("dry run: no request sent")
        return

    results = []
    index_files = {}

    try:
        for i, row in enumerate(rows, 1):
            task_id = row["task_id"]
            category = row["ablation_variant"]

            print(f"[progress] {i}/{len(rows)} {category} {task_id}",
                  flush=True)

            try:
                meta = process_one(
                    call, row, config, family, request_args, opts
                )
            except Exception as exc:
                meta = {
                    "experiment": ak.EXPERIMENT,
                    "task_id": task_id,
                    "problem_id": row.get("problem_id"),
                    "node_type": row.get("node_type"),
                    "mask_position_bin": row.get("mask_position_bin"),
                    "ablation_variant": category,
                    "ablation_category_number": row.get(
                        "ablation_category_number"
                    ),
                    "model_family": family,
                    "model": config["model_identifier"],
                    "model_identifier": config["model_identifier"],
                    "prompt_path": row.get("final_prompt_path"),
                    "prompt_sha256": row.get("prompt_sha256"),
                    "raw_completion_path": "",
                    "status": "error",
                    "error": f"{type(exc).__name__}:{exc}",
                    "config_path": config["_config_path"],
                    "generation_seconds": None,
                    "started_at": None,
                    "ended_at": None,
                    "response_len": None,
                }

            results.append(meta)

            if category not in index_files:
                index_path = ak.generation_dir(config, category) / "index.jsonl"
                index_path.parent.mkdir(parents=True, exist_ok=True)
                index_files[category] = index_path.open("a", encoding="utf-8")

            index_files[category].write(
                json.dumps(meta, ensure_ascii=False) + "\n"
            )
            index_files[category].flush()

            seconds = meta.get("generation_seconds")
            seconds_text = (
                f"{seconds:.2f}s" if isinstance(seconds, (int, float)) else "NA"
            )

            print(
                f"[done] {i}/{len(rows)} {category} {task_id} "
                f"status={meta.get('status')} "
                f"generation_seconds={seconds_text} "
                f"response_len={meta.get('response_len')}",
                flush=True,
            )

            if opts.sleep_seconds:
                time.sleep(opts.sleep_seconds)
    finally:
        for handle in index_files.values():
            handle.close()

    generated = sum(1 for r in results if r.get("status") == "generated")
    skipped = sum(1 for r in results if r.get("status") == "skipped_existing")
    errors = sum(1 for r in results if r.get("status") == "error")
    zero = sum(1 for r in results if r.get("response_len") == 0)

    times = [
        r["generation_seconds"] for r in results
        if isinstance(r.get("generation_seconds"), (int, float))
    ]

    summary = {
        "experiment": ak.EXPERIMENT,
        "model_family": family,
        "model_identifier": config["model_identifier"],
        "finished_at": now_iso(),
        "categories": chosen,
        "units_requested": len(results),
        "generated": generated,
        "skipped_existing": skipped,
        "errors": errors,
        "zero_length_responses": zero,
        "total_generation_seconds": round(sum(times), 2) if times else 0,
        "mean_generation_seconds": round(sum(times) / len(times), 2)
        if times else 0,
        "min_generation_seconds": round(min(times), 2) if times else 0,
        "max_generation_seconds": round(max(times), 2) if times else 0,
        "forced": bool(opts.force),
    }

    runs_path = generation_root / "generation_runs.jsonl"
    with runs_path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(summary, ensure_ascii=False) + "\n")

    print()
    for key, value in summary.items():
        print(f"{key}: {value}")
    print(f"run_log: {runs_path}")
