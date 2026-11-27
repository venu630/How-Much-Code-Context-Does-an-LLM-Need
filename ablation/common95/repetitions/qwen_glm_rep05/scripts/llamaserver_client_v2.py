#!/usr/bin/env python3
# LOCAL-MODEL REPETITION STUDY local_rep05: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/llamaserver_client_v2.py by build_local_rep_roots.py (2026-11-17); mechanical substitutions only, see PORT_LOG.json. Same prompts, settings, server launch, extractor, evaluator and pass criterion as run 1.
"""
Direct llama-server client for rq1_bench95_ablation_execution_local_rep05 (Qwen only).

Replaces the kit's call_ollama (common_solved_kit_bench95_reps/scripts/generate_qwen.py) for this experiment.
Everything the model sees is kept identical to the Ollama path that produced run 1:

  * server   : the llama-server binary bundled with Ollama 0.34.4, the same GGUF blob, the same command-line
               flags and runner environment Ollama used (captured from ~/ollama.log and /proc/<runner>/environ),
               launched by llama_server_nocache/start_llama_server.sh. Only --port differs, plus the
               prompt cache is disabled (--no-cache-prompt --cache-ram 0) and cache_prompt=false per request.
  * rendering: Ollama's built-in qwen3-coder renderer wraps /api/generate prompts as
                 <|im_start|>user\n{prompt}<|im_end|>\n<|im_start|>assistant\n
               Verified 2026-11-02: token counts equal run-1's recorded prompt_eval_count for 1045/1045 prompts,
               and a replay of the empirical-v1 sub_11 session (cache on) gave 95/95 byte-identical completions.
  * sampling : the parameter set Ollama transmitted, read from llama-server's own sampler log in run 1
               (temp 0, seed 42, top_k 1, top_p 1, min_p 0, typical 1, repeat_penalty 1, repeat_last_n 64,
               penalties 0, dry 0, top_n_sigma -1, xtc 0, mirostat 0, n_keep 4, n_predict 2048, chain
               penalties->dry->top_n_sigma->top_k->typical_p->top_p->min_p->xtc->temperature).
Returns (text, timing_meta) exactly like call_ollama so generate_common_v1.process_one is unchanged.
"""
import json
import time
import urllib.request
from datetime import datetime, timezone

RENDER_PREFIX = "<|im_start|>user\n"
RENDER_SUFFIX = "<|im_end|>\n<|im_start|>assistant\n"

FIXED_SAMPLING = {
    "min_p": 0.0, "typical_p": 1.0, "repeat_penalty": 1.0, "repeat_last_n": 64,
    "presence_penalty": 0.0, "frequency_penalty": 0.0, "dry_multiplier": 0.0,
    "top_n_sigma": -1.0, "xtc_probability": 0.0, "mirostat": 0, "n_keep": 4,
    "samplers": ["penalties", "dry", "top_n_sigma", "top_k", "typical_p", "top_p", "min_p", "xtc", "temperature"],
    "cache_prompt": False, "stream": False,
}


def now_iso():
    return datetime.now(timezone.utc).isoformat()


def render(prompt):
    return RENDER_PREFIX + prompt + RENDER_SUFFIX


def _post(url, payload, timeout):
    request = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"),
                                     headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8", errors="replace"))


def preflight(config):
    base = config["api_endpoint"].rsplit("/", 1)[0]
    health = json.loads(urllib.request.urlopen(base + "/health", timeout=10).read())
    props = json.loads(urllib.request.urlopen(base + "/props", timeout=10).read())
    want_blob = config["server_environment"]["model_blob"]
    if health.get("status") != "ok":
        raise RuntimeError(f"llama-server health: {health}")
    if props.get("model_path") != want_blob:
        raise RuntimeError(f"served model {props.get('model_path')} != {want_blob}")
    if props.get("total_slots") != 1:
        raise RuntimeError(f"total_slots {props.get('total_slots')} != 1")
    n_ctx = props.get("default_generation_settings", {}).get("n_ctx")
    if n_ctx != config["generation_parameters"]["num_ctx"]["sent"]:
        raise RuntimeError(f"server n_ctx {n_ctx} != configured num_ctx")
    return {"served_model_path": props.get("model_path"), "total_slots": props.get("total_slots"),
            "n_ctx": n_ctx, "endpoint": config["api_endpoint"],
            "prompt_cache": config["server_environment"]["prompt_cache"]}


def call_llamaserver(prompt, args):
    payload = dict(FIXED_SAMPLING)
    payload.update({
        "prompt": render(prompt),
        "n_predict": args.num_predict,
        "temperature": args.temperature,
        "seed": args.seed,
        "top_k": args.top_k,
        "top_p": args.top_p,
    })
    started_at = now_iso()
    start = time.perf_counter()
    data = _post(args.ollama_api_url, payload, args.api_timeout)
    ended_at = now_iso()
    generation_seconds = time.perf_counter() - start

    text = data.get("content", "")
    timings = data.get("timings", {}) or {}
    # No-cache guarantee: llama-server reports the number of prompt tokens taken from the cache in
    # timings.cache_n and the number actually processed in timings.prompt_n. (tokens_cached is the
    # context size after the request, not a reuse count.)
    if timings.get("cache_n", 0) != 0 or timings.get("prompt_n") != data.get("tokens_evaluated"):
        raise RuntimeError(f"server reused cached prompt tokens: cache_n={timings.get('cache_n')} "
                           f"prompt_n={timings.get('prompt_n')} tokens_evaluated={data.get('tokens_evaluated')}")
    stop_type = data.get("stop_type")
    timing_meta = {
        "started_at": started_at,
        "ended_at": ended_at,
        "generation_seconds": generation_seconds,
        "llamaserver_tokens_evaluated": data.get("tokens_evaluated"),
        "llamaserver_tokens_predicted": data.get("tokens_predicted"),
        "llamaserver_cache_n": timings.get("cache_n"),
        "llamaserver_prompt_n": timings.get("prompt_n"),
        "llamaserver_context_tokens_after": data.get("tokens_cached"),
        "llamaserver_prompt_ms": timings.get("prompt_ms"),
        "llamaserver_predicted_ms": timings.get("predicted_ms"),
        "llamaserver_stop_type": stop_type,
        "llamaserver_truncated": data.get("truncated"),
        "response_len": len(text),
        "done_reason": {"eos": "stop", "word": "stop", "limit": "length"}.get(stop_type, stop_type),
    }
    return text, timing_meta
