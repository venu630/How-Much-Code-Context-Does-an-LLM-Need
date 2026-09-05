#!/usr/bin/env python3
"""
Qwen3-Coder-Next Q8_0 generation for the 11 sampled category pairs.

LINEAGE
  new     : qwen_random_pair20/scripts/generate_qwen_pair_v1.py
  derived : qwen_combination_error_calibration/scripts/generate_qwen_combination_v1.py
  which   : itself derives from ablation_dataset/rq1_final56_ablation_execution_v1/
            scripts/generate_common_v1.py
  status  : NOT a copy of the request path. The frozen kit generator
            common_solved_kit/scripts/generate_qwen.py is IMPORTED and its
            verbatim call_ollama builds every payload, exactly as the released
            single-category driver does. The kit module CONFIG global is rebound
            to this experiment config, whose generation-parameter triples were
            recovered byte-for-byte from the released Qwen ablation config.
            generate_glm.verify_model_available is reused verbatim as the
            served-model preflight.

  changes vs generate_qwen_combination_v1:
    1. the unit of work is (pair_id, task_id); output lands under
       raw_outputs/<pair_key>/<task_id>/
    2. --batch is gone (single flat batch); --subsets becomes --pairs
    3. every requested pair is checked for membership of the FROZEN Stage 3
       sample before a single request is sent, and the sample manifest digest is
       re-verified against the Stage 3 record at start-up. A pair outside the
       sample cannot be generated.
    4. when the full run is requested the expected unit count (11 x 56 = 616) is
       asserted before any request, so a partial or inflated run is caught at the
       start rather than discovered in the results.

  unchanged: decoding parameters, request structure, retry policy (none at
             script level), sequential execution with concurrency 1, sleep 0.0,
             the prompt digest gate that aborts a unit rather than sending an
             unverified prompt, and the resume rule (skip when both output files
             exist unless --force).

This module never imports the evaluator, never reads tests.json and never
executes a benchmark program.
"""
import argparse, json, sys, time
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import pair_kit_v1 as pk

FAMILY = "qwen"
N_TASKS = 56
N_PAIRS = 11
SAMPLE_META = pk.NEW / "manifests/random_11_pairs_seed42_metadata.json"


def now_iso():
    return datetime.now(timezone.utc).isoformat()


def build_adapter(config):
    module = pk.load_kit_module("generate_qwen.py", "kit_generate_qwen")
    module.CONFIG = config
    glm = pk.load_kit_module("generate_glm.py", "kit_generate_glm")

    args = argparse.Namespace(
        model=config["model"]["model_identifier"],
        ollama_api_url=config["model"]["api_endpoint"],
        temperature=pk.sent_value(config, "temperature"),
        seed=pk.sent_value(config, "seed"),
        top_k=pk.sent_value(config, "top_k"),
        top_p=pk.sent_value(config, "top_p"),
        num_predict=pk.sent_value(config, "num_predict"),
        num_ctx=pk.sent_value(config, "num_ctx"),
        api_timeout=config["api_timeout_seconds"],
    )

    def preflight():
        served = glm.verify_model_available(
            args.ollama_api_url, args.model, config["model"]["quantization"])
        return {"served_quantization": served, "endpoint": args.ollama_api_url}

    return (lambda prompt: module.call_ollama(prompt, args)), args, preflight


def request_parameters(args):
    return {n: getattr(args, n) for n in
            ["temperature", "seed", "top_k", "top_p", "num_ctx", "num_predict"]}


def process_one(call, row, config, request_args, opts):
    task_id = row["task_id"]
    pair_id = row["pair_id"]

    task_dir = pk.generation_dir(pair_id) / task_id
    task_dir.mkdir(parents=True, exist_ok=True)
    raw_path = task_dir / "raw_completion.txt"
    meta_path = task_dir / "generation_metadata.json"

    # resume: a stored completion is never regenerated because it later failed
    # evaluation -- only absence of output triggers a call.
    if raw_path.exists() and meta_path.exists() and not opts.force:
        meta = json.loads(meta_path.read_text())
        meta["status"] = "skipped_existing"
        return meta

    prompt_path = Path(row["final_prompt_path"])
    digest = pk.sha256_file(prompt_path)
    if digest != row["prompt_sha256"]:
        raise RuntimeError("%s/%s: prompt digest mismatch for %s"
                           % (task_id, pair_id, prompt_path))

    prompt = pk.safe_read(prompt_path)
    raw_completion, timing_meta = call(prompt)
    raw_path.write_text(raw_completion, encoding="utf-8")

    meta = {
        "experiment": pk.EXPERIMENT,
        "task_id": task_id,
        "problem_id": row.get("problem_id"),
        "node_type": row.get("node_type"),
        "mask_position_bin": row.get("mask_position_bin"),
        "pair_id": pair_id,
        "pair_key": row.get("pair_key"),
        "ablation_variant": pair_id,
        "pair_categories": row.get("pair_categories"),
        "pair_category_names": row.get("pair_category_names"),
        "combination_size": row.get("combination_size"),
        "sample_order": row.get("sample_order"),
        "model_family": FAMILY,
        "model": request_args.model,
        "model_identifier": config["model"]["model_identifier"],
        "quantization": config["model"]["quantization"],
        "prompt_path": str(prompt_path),
        "prompt_sha256": digest,
        "raw_completion_path": str(raw_path),
        "metadata_path": str(meta_path),
        "status": "generated",
        "config_path": config["_config_path"],
        "run_id": opts.run_id,
        "timestamp": now_iso(),
        "evaluation_target": row["evaluation_target"],
        "evaluation_target_path": row["masked_path"],
        "request_parameters": request_parameters(request_args),
        **timing_meta,
    }
    meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    return meta


def main():
    p = argparse.ArgumentParser(description="Qwen pair generation (%s)" % pk.EXPERIMENT)
    p.add_argument("--pairs", default="all", help="all or a comma list of pair ids like 06+07")
    p.add_argument("--tasks", default=None)
    p.add_argument("--limit-per-pair", type=int, default=None)
    p.add_argument("--all", action="store_true",
                   help="required to run without a limit, mirroring the baseline generators")
    p.add_argument("--force", action="store_true")
    p.add_argument("--sleep-seconds", type=float, default=0.0)
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--run-id", default=None)
    opts = p.parse_args()
    opts.run_id = opts.run_id or ("run_%s" % datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ"))

    config = pk.load_config()
    if not opts.all and opts.limit_per_pair is None and not opts.tasks:
        opts.limit_per_pair = 1

    # ---- the frozen sample is the only admissible pair set ------------------
    recorded = json.load(SAMPLE_META.open())["outputs"]["sample_manifest"]["sha256"]
    actual = pk.sha256_file(pk.SAMPLE_MANIFEST)
    if recorded != actual:
        raise RuntimeError("sample manifest changed since Stage 3: recorded=%s actual=%s"
                           % (recorded, actual))

    available = pk.available_pairs()
    chosen = available if opts.pairs in (None, "", "all") else \
        [s.strip() for s in opts.pairs.split(",") if s.strip()]
    for pid in chosen:
        pk.require_sampled(pid)          # hard refusal for anything off-sample
    unknown = [s for s in chosen if s not in available]
    if unknown:
        raise ValueError("no constructed dataset for pairs: %s" % unknown)

    rows = []
    for pair_id in chosen:
        srows = pk.build_run_rows(pair_id, verify=True, verify_tests=True)
        if opts.tasks:
            wanted = [t.strip() for t in opts.tasks.split(",") if t.strip()]
            srows = [r for r in srows if r["task_id"] in wanted]
        if opts.limit_per_pair is not None:
            srows = srows[: opts.limit_per_pair]
        rows.extend(srows)

    full_run = (opts.all and not opts.tasks and opts.limit_per_pair is None
                and opts.pairs in (None, "", "all"))
    if full_run:
        if len(chosen) != N_PAIRS or len(rows) != N_PAIRS * N_TASKS:
            raise RuntimeError("full run must cover %d pairs and %d units; got %d and %d"
                               % (N_PAIRS, N_PAIRS * N_TASKS, len(chosen), len(rows)))

    keys = {(r["pair_id"], r["task_id"]) for r in rows}
    if len(keys) != len(rows):
        raise RuntimeError("duplicate (pair_id, task_id) in the run plan")

    call, request_args, preflight = build_adapter(config)
    root = pk.generation_dir()
    root.mkdir(parents=True, exist_ok=True)

    print("experiment : %s" % pk.EXPERIMENT)
    print("config     : %s" % config["_config_path"])
    print("model      : %s (%s)" % (config["model"]["model_identifier"],
                                    config["model"]["quantization"]))
    print("sample     : %s VERIFIED" % actual)
    print("pairs      : %d   units: %d   full_run: %s" % (len(chosen), len(rows), full_run))
    print("run_id     : %s" % opts.run_id)
    print("output     : %s" % root)
    print("decoding   : %s" % request_parameters(request_args), flush=True)
    for k, v in preflight().items():
        print("preflight %s: %s" % (k, v))
    print(flush=True)

    if opts.dry_run:
        print("dry run: no request sent")
        return

    results, index_files = [], {}
    try:
        for i, row in enumerate(rows, 1):
            tid, pid = row["task_id"], row["pair_id"]
            try:
                meta = process_one(call, row, config, request_args, opts)
            except Exception as exc:
                meta = {"experiment": pk.EXPERIMENT, "task_id": tid,
                        "pair_id": pid, "pair_key": row.get("pair_key"),
                        "ablation_variant": pid, "model_family": FAMILY,
                        "model_identifier": config["model"]["model_identifier"],
                        "prompt_path": row.get("final_prompt_path"),
                        "prompt_sha256": row.get("prompt_sha256"),
                        "raw_completion_path": "", "status": "error",
                        "error": "%s:%s" % (type(exc).__name__, exc),
                        "config_path": config["_config_path"],
                        "run_id": opts.run_id, "timestamp": now_iso(),
                        "generation_seconds": None, "response_len": None}
            results.append(meta)

            if pid not in index_files:
                ip = pk.generation_dir(pid) / "index.jsonl"
                ip.parent.mkdir(parents=True, exist_ok=True)
                index_files[pid] = ip.open("a", encoding="utf-8")
            index_files[pid].write(json.dumps(meta, ensure_ascii=False) + "\n")
            index_files[pid].flush()

            s = meta.get("generation_seconds")
            print("[%4d/%4d] %-7s %s status=%-16s %ss len=%s"
                  % (i, len(rows), pid, tid, meta.get("status"),
                     ("%.2f" % s) if isinstance(s, (int, float)) else "NA",
                     meta.get("response_len")), flush=True)
            if opts.sleep_seconds:
                time.sleep(opts.sleep_seconds)
    finally:
        for h in index_files.values():
            h.close()

    times = [r["generation_seconds"] for r in results
             if isinstance(r.get("generation_seconds"), (int, float))]
    summary = {
        "experiment": pk.EXPERIMENT, "model_family": FAMILY,
        "model_identifier": config["model"]["model_identifier"],
        "run_id": opts.run_id, "finished_at": now_iso(), "pairs": chosen,
        "units_requested": len(results),
        "generated": sum(1 for r in results if r.get("status") == "generated"),
        "skipped_existing": sum(1 for r in results if r.get("status") == "skipped_existing"),
        "errors": sum(1 for r in results if r.get("status") == "error"),
        "zero_length_responses": sum(1 for r in results if r.get("response_len") == 0),
        "total_generation_seconds": round(sum(times), 2) if times else 0,
        "mean_generation_seconds": round(sum(times) / len(times), 2) if times else 0,
        "min_generation_seconds": round(min(times), 2) if times else 0,
        "max_generation_seconds": round(max(times), 2) if times else 0,
        "forced": bool(opts.force),
    }
    runs = root / "generation_runs.jsonl"
    with runs.open("a", encoding="utf-8") as h:
        h.write(json.dumps(summary, ensure_ascii=False) + "\n")
    print()
    for k, v in summary.items():
        print("%s: %s" % (k, v))
    print("run_log: %s" % runs)


if __name__ == "__main__":
    main()
