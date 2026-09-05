#!/usr/bin/env python3
"""
Qwen3-Coder-Next Q8_0 generation for combination subsets.

LINEAGE
  new     : qwen_combination_error_calibration/scripts/generate_qwen_combination_v1.py
  derived : ablation_dataset/rq1_final56_ablation_execution_v1/scripts/generate_common_v1.py
  status  : NOT a copy of the request path. The frozen kit generator
            common_solved_kit/scripts/generate_qwen.py is IMPORTED and its
            verbatim call_ollama builds every payload, exactly as the released
            single-category driver does. The kit module CONFIG global is
            rebound to this experiment config, whose generation-parameter
            triples were recovered byte-for-byte from the released Qwen
            ablation config. generate_glm.verify_model_available is reused
            verbatim as the served-model preflight.

  changes : the unit of work is (subset_id, task_id); output lands under
            <batch>/raw_outputs/<subset_id>/<task_id>/.

  unchanged: decoding parameters, request structure, retry policy (none at
             script level), sequential execution with concurrency 1, sleep 0.0,
             and the resume rule (skip when both output files exist unless
             --force).

  A prompt digest gate aborts a unit rather than sending an unverified prompt.

This module never imports the evaluator, never reads tests.json and never
executes a benchmark program.
"""
import argparse, json, sys, time
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import combination_kit_v1 as ck

FAMILY = "qwen"


def now_iso():
    return datetime.now(timezone.utc).isoformat()


def build_adapter(config):
    module = ck.load_kit_module("generate_qwen.py", "kit_generate_qwen")
    module.CONFIG = config
    glm = ck.load_kit_module("generate_glm.py", "kit_generate_glm")

    args = argparse.Namespace(
        model=config["model"]["model_identifier"],
        ollama_api_url=config["model"]["api_endpoint"],
        temperature=ck.sent_value(config, "temperature"),
        seed=ck.sent_value(config, "seed"),
        top_k=ck.sent_value(config, "top_k"),
        top_p=ck.sent_value(config, "top_p"),
        num_predict=ck.sent_value(config, "num_predict"),
        num_ctx=ck.sent_value(config, "num_ctx"),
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
    subset_id = row["subset_id"]

    task_dir = ck.generation_dir(row["batch"], subset_id) / task_id
    task_dir.mkdir(parents=True, exist_ok=True)
    raw_path = task_dir / "raw_completion.txt"
    meta_path = task_dir / "generation_metadata.json"

    if raw_path.exists() and meta_path.exists() and not opts.force:
        meta = json.loads(meta_path.read_text())
        meta["status"] = "skipped_existing"
        return meta

    prompt_path = Path(row["final_prompt_path"])
    digest = ck.sha256_file(prompt_path)
    if digest != row["prompt_sha256"]:
        raise RuntimeError("%s/%s: prompt digest mismatch for %s"
                           % (task_id, subset_id, prompt_path))

    prompt = ck.safe_read(prompt_path)
    raw_completion, timing_meta = call(prompt)
    raw_path.write_text(raw_completion, encoding="utf-8")

    meta = {
        "experiment": ck.EXPERIMENT,
        "batch": row["batch"],
        "task_id": task_id,
        "problem_id": row.get("problem_id"),
        "node_type": row.get("node_type"),
        "mask_position_bin": row.get("mask_position_bin"),
        "subset_id": subset_id,
        "ablation_variant": subset_id,
        "combination_categories": row.get("combination_categories"),
        "combination_category_names": row.get("combination_category_names"),
        "combination_size": row.get("combination_size"),
        "model_family": FAMILY,
        "model": request_args.model,
        "model_identifier": config["model"]["model_identifier"],
        "prompt_path": str(prompt_path),
        "prompt_sha256": digest,
        "raw_completion_path": str(raw_path),
        "metadata_path": str(meta_path),
        "status": "generated",
        "config_path": config["_config_path"],
        "evaluation_target": row["evaluation_target"],
        "evaluation_target_path": row["masked_path"],
        "request_parameters": request_parameters(request_args),
        **timing_meta,
    }
    meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    return meta


def main():
    p = argparse.ArgumentParser(description="Qwen combination generation (%s)" % ck.EXPERIMENT)
    p.add_argument("--batch", required=True, choices=list(ck.BATCHES))
    p.add_argument("--subsets", default="all", help="all or a comma list of subset ids")
    p.add_argument("--tasks", default=None)
    p.add_argument("--limit-per-subset", type=int, default=None)
    p.add_argument("--all", action="store_true",
                   help="required to run without a limit, mirroring the baseline generators")
    p.add_argument("--force", action="store_true")
    p.add_argument("--sleep-seconds", type=float, default=0.0)
    p.add_argument("--dry-run", action="store_true")
    opts = p.parse_args()

    config = ck.load_config()
    if not opts.all and opts.limit_per_subset is None and not opts.tasks:
        opts.limit_per_subset = 1

    available = ck.available_subsets(opts.batch)
    chosen = available if opts.subsets in (None, "", "all") else \
        [s.strip() for s in opts.subsets.split(",") if s.strip()]
    unknown = [s for s in chosen if s not in available]
    if unknown:
        raise ValueError("unknown subsets for batch %s: %s" % (opts.batch, unknown))

    rows = []
    for subset_id in chosen:
        srows = ck.build_run_rows(opts.batch, subset_id, verify=True, verify_tests=True)
        if opts.tasks:
            wanted = [t.strip() for t in opts.tasks.split(",") if t.strip()]
            srows = [r for r in srows if r["task_id"] in wanted]
        if opts.limit_per_subset is not None:
            srows = srows[: opts.limit_per_subset]
        rows.extend(srows)

    call, request_args, preflight = build_adapter(config)
    root = ck.generation_dir(opts.batch)
    root.mkdir(parents=True, exist_ok=True)

    print("experiment : %s" % ck.EXPERIMENT)
    print("config     : %s" % config["_config_path"])
    print("model      : %s" % config["model"]["model_identifier"])
    print("batch      : %s   subsets: %d   units: %d" % (opts.batch, len(chosen), len(rows)))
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
            tid, sid = row["task_id"], row["subset_id"]
            try:
                meta = process_one(call, row, config, request_args, opts)
            except Exception as exc:
                meta = {"experiment": ck.EXPERIMENT, "batch": row["batch"], "task_id": tid,
                        "subset_id": sid, "ablation_variant": sid, "model_family": FAMILY,
                        "model_identifier": config["model"]["model_identifier"],
                        "prompt_path": row.get("final_prompt_path"),
                        "prompt_sha256": row.get("prompt_sha256"),
                        "raw_completion_path": "", "status": "error",
                        "error": "%s:%s" % (type(exc).__name__, exc),
                        "config_path": config["_config_path"],
                        "generation_seconds": None, "response_len": None}
            results.append(meta)

            if sid not in index_files:
                ip = ck.generation_dir(opts.batch, sid) / "index.jsonl"
                ip.parent.mkdir(parents=True, exist_ok=True)
                index_files[sid] = ip.open("a", encoding="utf-8")
            index_files[sid].write(json.dumps(meta, ensure_ascii=False) + "\n")
            index_files[sid].flush()

            s = meta.get("generation_seconds")
            print("[%4d/%4d] %-7s %s status=%-16s %ss len=%s"
                  % (i, len(rows), sid, tid, meta.get("status"),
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
        "experiment": ck.EXPERIMENT, "batch": opts.batch, "model_family": FAMILY,
        "model_identifier": config["model"]["model_identifier"],
        "finished_at": now_iso(), "subsets": chosen,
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
