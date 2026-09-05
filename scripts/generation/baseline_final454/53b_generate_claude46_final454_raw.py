#!/usr/bin/env python3
"""
Claude Sonnet 4.6 raw completion generation for the final-454 baseline.

Derived from old_dataset_198/scripts/33b_generate_claude46_final198_raw.py.

Changes from the final-198 generator:

  1. Decoding parameters are loaded from
     configs/claude_final454_baseline.json. The values are identical to the
     final-198 defaults.
  2. The prepared final-454 manifest is consumed, with absolute paths.
  3. The API key is loaded from configs/secrets/claude.env into the
     environment rather than being assumed present. No key value is ever
     printed.
  4. The client is constructed once instead of per request. This is a
     connection-reuse change only; the request payload is unchanged.

The request carries temperature 0 and max_tokens 1024 and nothing else. The
Messages API has no seed parameter, and top_k, top_p and extended thinking
were deliberately not sent in the final-198 baseline, so they remain absent
here. The anthropic SDK's default of two implicit retries is preserved.
"""

import argparse
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from anthropic import Anthropic

sys.path.insert(0, str(Path(__file__).resolve().parent))

import common_final454 as cf

CONFIG = cf.load_config("claude")

RAW_DIR = cf.PROJECT_ROOT / CONFIG["output"]["raw_generation_dir"]
RAW_INDEX = RAW_DIR / "claude46_raw_generation_index.jsonl"
REPORT = RAW_DIR / "claude46_raw_generation_report.txt"

DEFAULT_SECRET_FILE = cf.PROJECT_ROOT / CONFIG["credentials"]["secret_file"]


def now_iso():
    return datetime.now(timezone.utc).isoformat()


def call_claude(client, prompt, args):
    start = time.perf_counter()
    started_at = now_iso()

    response = client.messages.create(
        model=args.model,
        max_tokens=args.max_tokens,
        temperature=args.temperature,
        messages=[{"role": "user", "content": prompt}],
    )

    ended_at = now_iso()
    generation_seconds = time.perf_counter() - start

    text_parts = []
    for block in response.content:
        if getattr(block, "type", None) == "text":
            text_parts.append(block.text)

    try:
        usage = response.usage.model_dump()
    except Exception:
        try:
            usage = dict(response.usage)
        except Exception:
            usage = {}

    text = "".join(text_parts)

    return text, {
        "started_at": started_at,
        "ended_at": ended_at,
        "generation_seconds": generation_seconds,
        "usage": usage,
        "stop_reason": getattr(response, "stop_reason", None),
        "response_len": len(text),
    }


def process_one(client, row, args):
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

    raw_completion, timing_meta = call_claude(client, prompt, args)
    raw_path.write_text(raw_completion, encoding="utf-8")

    meta = {
        "task_id": task_id,
        "problem_id": row.get("problem_id"),
        "node_type": row.get("node_type"),
        "mask_position_bin": row.get("mask_position_bin"),
        "model": args.model,
        "prompt_path": str(prompt_path),
        "prompt_sha256": row.get("prompt_sha256"),
        "raw_completion_path": str(raw_path),
        "metadata_path": str(meta_path),
        "status": "generated",
        "config_path": CONFIG["_config_path"],
        "temperature": args.temperature,
        "max_tokens": args.max_tokens,
        **timing_meta,
    }

    meta_path.write_text(
        json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return meta


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", default=str(cf.PREPARED_MANIFEST))
    parser.add_argument("--model", default=None)
    parser.add_argument("--env-file", default=str(DEFAULT_SECRET_FILE))
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--force", action="store_true")

    parser.add_argument("--max-tokens", type=int,
                        default=cf.sent_value(CONFIG, "max_tokens"))
    parser.add_argument("--temperature", type=float,
                        default=cf.sent_value(CONFIG, "temperature"))
    parser.add_argument("--sleep-seconds", type=float,
                        default=CONFIG["sleep_seconds_between_tasks"])

    args = parser.parse_args()

    credential_status = cf.load_secret_env(
        args.env_file, [CONFIG["credentials"]["env_var"]]
    )

    if args.model is None:
        args.model = os.environ.get(
            CONFIG["credentials"]["model_env_var"], CONFIG["model_identifier"]
        )

    if args.model != CONFIG["model_identifier"]:
        raise RuntimeError(
            f"Model mismatch: resolved {args.model!r} but the configuration "
            f"names {CONFIG['model_identifier']!r}. Silent model substitution "
            "is not permitted."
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
    print(
        f"credential {CONFIG['credentials']['env_var']}: "
        f"{credential_status[CONFIG['credentials']['env_var']]}"
    )
    print(
        f"decoding: temperature={args.temperature} "
        f"max_tokens={args.max_tokens} "
        "(seed unsupported; top_k, top_p and thinking deliberately not sent)",
        flush=True,
    )

    client = Anthropic(api_key=os.environ[CONFIG["credentials"]["env_var"]])
    results = []

    with RAW_INDEX.open("w", encoding="utf-8") as index_file:
        for i, row in enumerate(rows, 1):
            task_id = row["task_id"]
            print(f"[progress] {i}/{len(rows)} {task_id}", flush=True)

            try:
                meta = process_one(client, row, args)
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
                f"generation_seconds={seconds_text}",
                flush=True,
            )

            if args.sleep_seconds:
                time.sleep(args.sleep_seconds)

    generated = sum(1 for r in results if r.get("status") == "generated")
    skipped = sum(1 for r in results if r.get("status") == "skipped_existing")
    errors = sum(1 for r in results if r.get("status") == "error")
    zero_response = sum(1 for r in results if r.get("response_len") == 0)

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
        "Claude Sonnet 4.6 raw completion generation report (final-454)",
        "=" * 80,
        f"config: {CONFIG['_config_path']}",
        f"manifest: {manifest_path}",
        f"model: {args.model}",
        f"deterministic_options: temperature={args.temperature} "
        f"max_tokens={args.max_tokens}",
        f"tasks_requested: {len(results)}",
        f"generated: {generated}",
        f"skipped_existing: {skipped}",
        f"errors: {errors}",
        f"zero_response_count: {zero_response}",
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
    print("total_generation_seconds:", round(total_time, 2))
    print("avg_generation_seconds_per_task:", round(avg_time, 2))
    print("raw_index:", RAW_INDEX)
    print("report:", REPORT)


if __name__ == "__main__":
    main()
