#!/usr/bin/env python3
"""
GLM-4.5-Air Q5_K_M raw completion generation for the final-454 baseline.

Derived from old_dataset_198/scripts/34b_generate_glm45air_final198_raw.py.

Changes from the final-198 generator:

  1. Decoding parameters are loaded from configs/glm_final454_baseline.json.
     The values are identical to the final-198 defaults.
  2. The prepared final-454 manifest is consumed, with absolute paths.
  3. The endpoint defaults to the port recorded in the final-198 generation
     report (11434), not the 11439 named in the old glm45_air.env, which is
     not listening.
  4. The run aborts before the first request if the ollama tag list does not
     advertise the exact model and quantization named in the configuration.
     The final-198 script trusted the tag string; verifying it prevents a
     silent substitution of a different GLM build.

think=False is preserved. The report counts zero-length responses and any
non-empty thinking field, both of which must remain 0.
"""

import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))

import common_final454 as cf

CONFIG = cf.load_config("glm")

RAW_DIR = cf.PROJECT_ROOT / CONFIG["output"]["raw_generation_dir"]
RAW_INDEX = RAW_DIR / "glm45air_raw_generation_index.jsonl"
REPORT = RAW_DIR / "glm45air_raw_generation_report.txt"


def now_iso():
    return datetime.now(timezone.utc).isoformat()


def verify_model_available(api_url, model_identifier, expected_quantization):
    tags_url = api_url.replace("/api/generate", "/api/tags")

    response = requests.get(tags_url, timeout=30)
    response.raise_for_status()

    models = {m["name"]: m for m in response.json().get("models", [])}

    if model_identifier not in models:
        raise RuntimeError(
            f"Model {model_identifier!r} is not served at {tags_url}. "
            f"Available: {sorted(models)}. Silent model substitution is not "
            "permitted."
        )

    served_quantization = (
        models[model_identifier].get("details", {}).get("quantization_level")
    )

    if expected_quantization and served_quantization != expected_quantization:
        raise RuntimeError(
            f"Quantization mismatch for {model_identifier}: served "
            f"{served_quantization!r}, configuration names "
            f"{expected_quantization!r}."
        )

    return served_quantization


def call_glm(prompt, args):
    payload = {
        "model": args.model,
        "prompt": prompt,
        "stream": cf.sent_value(CONFIG, "stream"),
        "think": cf.sent_value(CONFIG, "think"),
        "options": {
            "num_ctx": args.num_ctx,
            "num_predict": args.num_predict,
            "seed": args.seed,
            "temperature": args.temperature,
            "top_k": args.top_k,
            "top_p": args.top_p,
        },
    }

    started_at = now_iso()
    start = time.perf_counter()

    response = requests.post(
        args.ollama_api_url, json=payload, timeout=args.api_timeout
    )
    response.raise_for_status()
    data = response.json()

    ended_at = now_iso()
    generation_seconds = time.perf_counter() - start

    text = data.get("response") or ""
    thinking = data.get("thinking") or ""

    timing_meta = {
        "started_at": started_at,
        "ended_at": ended_at,
        "generation_seconds": generation_seconds,
        "ollama_total_duration_ns": data.get("total_duration"),
        "ollama_load_duration_ns": data.get("load_duration"),
        "ollama_prompt_eval_count": data.get("prompt_eval_count"),
        "ollama_prompt_eval_duration_ns": data.get("prompt_eval_duration"),
        "ollama_eval_count": data.get("eval_count"),
        "ollama_eval_duration_ns": data.get("eval_duration"),
        "response_len": len(text),
        "thinking_len": len(thinking),
        "done_reason": data.get("done_reason"),
    }

    return text, timing_meta


def process_one(row, args):
    task_id = row["task_id"]
    task_raw_dir = RAW_DIR / task_id
    task_raw_dir.mkdir(parents=True, exist_ok=True)

    raw_path = task_raw_dir / "raw_completion.txt"
    meta_path = task_raw_dir / "generation_metadata.json"

    if raw_path.exists() and meta_path.exists() and not args.force:
        meta = json.loads(meta_path.read_text())
        meta["status"] = "skipped_existing"
        return meta

    prompt_path = Path(row["final_prompt_path"])
    prompt = cf.safe_read(prompt_path)

    raw_completion, timing_meta = call_glm(prompt, args)
    raw_path.write_text(raw_completion, encoding="utf-8")

    meta = {
        "task_id": task_id,
        "problem_id": row.get("problem_id"),
        "node_type": row.get("node_type"),
        "mask_position_bin": row.get("mask_position_bin"),
        "model": args.model,
        "ollama_api_url": args.ollama_api_url,
        "prompt_path": str(prompt_path),
        "prompt_sha256": row.get("prompt_sha256"),
        "raw_completion_path": str(raw_path),
        "metadata_path": str(meta_path),
        "status": "generated",
        "config_path": CONFIG["_config_path"],
        "num_ctx": args.num_ctx,
        "num_predict": args.num_predict,
        "seed": args.seed,
        "temperature": args.temperature,
        "top_k": args.top_k,
        "top_p": args.top_p,
        "think": cf.sent_value(CONFIG, "think"),
        **timing_meta,
    }

    meta_path.write_text(
        json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return meta


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", default=str(cf.PREPARED_MANIFEST))
    parser.add_argument("--model", default=CONFIG["model_identifier"])
    parser.add_argument("--ollama-api-url", default=CONFIG["api_endpoint"])
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--skip-model-check", action="store_true")

    parser.add_argument("--num-ctx", type=int,
                        default=cf.sent_value(CONFIG, "num_ctx"))
    parser.add_argument("--num-predict", type=int,
                        default=cf.sent_value(CONFIG, "num_predict"))
    parser.add_argument("--seed", type=int,
                        default=cf.sent_value(CONFIG, "seed"))
    parser.add_argument("--temperature", type=float,
                        default=cf.sent_value(CONFIG, "temperature"))
    parser.add_argument("--top-k", type=int,
                        default=cf.sent_value(CONFIG, "top_k"))
    parser.add_argument("--top-p", type=float,
                        default=cf.sent_value(CONFIG, "top_p"))
    parser.add_argument("--api-timeout", type=int,
                        default=CONFIG["api_timeout_seconds"])
    parser.add_argument("--sleep-seconds", type=float,
                        default=CONFIG["sleep_seconds_between_tasks"])

    args = parser.parse_args()

    if args.model != CONFIG["model_identifier"]:
        raise RuntimeError(
            f"Model mismatch: requested {args.model!r} but the configuration "
            f"names {CONFIG['model_identifier']!r}. Silent model substitution "
            "is not permitted."
        )

    served_quantization = None
    if not args.skip_model_check:
        served_quantization = verify_model_available(
            args.ollama_api_url, args.model, CONFIG["quantization"]
        )

    manifest_path = Path(args.manifest)
    rows = cf.read_jsonl(manifest_path)

    if not args.all:
        if args.limit is None:
            args.limit = 3
        rows = rows[: args.limit]
    elif args.limit is not None:
        rows = rows[: args.limit]

    RAW_DIR.mkdir(parents=True, exist_ok=True)

    print(f"config: {CONFIG['_config_path']}")
    print(f"model: {args.model}")
    print(f"served_quantization: {served_quantization}")
    print(f"endpoint: {args.ollama_api_url}")
    print(
        f"decoding: temperature={args.temperature} seed={args.seed} "
        f"top_k={args.top_k} top_p={args.top_p} "
        f"num_ctx={args.num_ctx} num_predict={args.num_predict} "
        f"think={cf.sent_value(CONFIG, 'think')}",
        flush=True,
    )

    results = []

    with RAW_INDEX.open("w", encoding="utf-8") as index_file:
        for i, row in enumerate(rows, 1):
            task_id = row["task_id"]
            print(f"[progress] {i}/{len(rows)} {task_id}", flush=True)

            try:
                meta = process_one(row, args)
            except Exception as exc:
                meta = {
                    "task_id": task_id,
                    "problem_id": row.get("problem_id"),
                    "node_type": row.get("node_type"),
                    "mask_position_bin": row.get("mask_position_bin"),
                    "model": args.model,
                    "prompt_path": row.get("final_prompt_path"),
                    "raw_completion_path": "",
                    "status": "error",
                    "error": f"{type(exc).__name__}:{exc}",
                    "generation_seconds": None,
                    "started_at": None,
                    "ended_at": None,
                    "response_len": None,
                    "thinking_len": None,
                }

            results.append(meta)
            index_file.write(json.dumps(meta, ensure_ascii=False) + "\n")
            index_file.flush()

            seconds = meta.get("generation_seconds")
            seconds_text = (
                f"{seconds:.2f}s" if isinstance(seconds, (int, float)) else "NA"
            )

            print(
                f"[done] {i}/{len(rows)} {task_id} "
                f"status={meta.get('status')} "
                f"generation_seconds={seconds_text} "
                f"response_len={meta.get('response_len')} "
                f"thinking_len={meta.get('thinking_len')}",
                flush=True,
            )

            if args.sleep_seconds:
                time.sleep(args.sleep_seconds)

    generated = sum(1 for r in results if r.get("status") == "generated")
    skipped = sum(1 for r in results if r.get("status") == "skipped_existing")
    errors = sum(1 for r in results if r.get("status") == "error")
    zero_response = sum(1 for r in results if r.get("response_len") == 0)
    nonzero_thinking = sum(
        1 for r in results if (r.get("thinking_len") or 0) > 0
    )

    times = [
        r["generation_seconds"]
        for r in results
        if isinstance(r.get("generation_seconds"), (int, float))
    ]

    if times:
        total_time = sum(times)
        avg_time = total_time / len(times)
        min_time = min(times)
        max_time = max(times)
    else:
        total_time = avg_time = min_time = max_time = 0

    lines = [
        "GLM-4.5-Air Q5_K_M raw completion generation report (final-454)",
        "=" * 80,
        f"config: {CONFIG['_config_path']}",
        f"manifest: {manifest_path}",
        f"model: {args.model}",
        f"served_quantization: {served_quantization}",
        f"ollama_api_url: {args.ollama_api_url}",
        f"deterministic_options: temperature={args.temperature} "
        f"seed={args.seed} top_k={args.top_k} top_p={args.top_p} "
        f"num_ctx={args.num_ctx} num_predict={args.num_predict} "
        f"think={cf.sent_value(CONFIG, 'think')}",
        f"tasks_requested: {len(results)}",
        f"generated: {generated}",
        f"skipped_existing: {skipped}",
        f"errors: {errors}",
        f"zero_response_count: {zero_response}",
        f"nonzero_thinking_count: {nonzero_thinking}",
        "",
        f"total_generation_seconds: {total_time:.2f}",
        f"avg_generation_seconds_per_task: {avg_time:.2f}",
        f"min_generation_seconds: {min_time:.2f}",
        f"max_generation_seconds: {max_time:.2f}",
        "",
        f"raw_dir: {RAW_DIR}",
        f"raw_index: {RAW_INDEX}",
    ]

    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("tasks_requested:", len(results))
    print("generated:", generated)
    print("skipped_existing:", skipped)
    print("errors:", errors)
    print("zero_response_count:", zero_response)
    print("nonzero_thinking_count:", nonzero_thinking)
    print("total_generation_seconds:", round(total_time, 2))
    print("avg_generation_seconds_per_task:", round(avg_time, 2))
    print("raw_index:", RAW_INDEX)
    print("report:", REPORT)


if __name__ == "__main__":
    main()
