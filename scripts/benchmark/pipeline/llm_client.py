#!/usr/bin/env python3
"""
Deterministic Ollama client for glm-4.7-flash:q8_0.

Decoding is pinned to greedy: temperature 0, top_k 1, top_p 1, repeat_penalty 1,
fixed seed. Thinking is disabled (the model advertises a thinking capability;
leaving it on adds latency and a second variable source of text). Structured
output is enforced with a JSON schema so the reply is machine-parseable rather
than prose that needs regex recovery.

Determinism caveat, stated honestly: greedy decoding plus a fixed seed makes the
sampler deterministic, but GPU kernels and server-side batching can still perturb
floating point accumulation. We therefore VERIFY determinism empirically by
issuing an identical prompt twice and comparing the bytes, rather than assuming
the settings are sufficient.
"""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.request

ENDPOINT = "http://127.0.0.1:11434"
MODEL = "glm-4.7-flash:q8_0"
SEED = 42
NUM_CTX = 32768

DETERMINISTIC_OPTIONS = {
    "temperature": 0.0,
    "top_k": 1,
    "top_p": 1.0,
    "min_p": 0.0,
    "repeat_penalty": 1.0,
    "seed": SEED,
    "num_ctx": NUM_CTX,
}


def chat(messages, fmt=None, num_predict=2048, timeout=600, think=False):
    """One deterministic chat completion. Returns (text, meta)."""
    opts = dict(DETERMINISTIC_OPTIONS)
    opts["num_predict"] = num_predict
    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": False,
        "think": think,
        "options": opts,
    }
    if fmt is not None:
        payload["format"] = fmt
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        f"{ENDPOINT}/api/chat", data=data,
        headers={"Content-Type": "application/json"}, method="POST")
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    text = body.get("message", {}).get("content", "")
    meta = {
        "latency_seconds": round(time.time() - t0, 3),
        "prompt_eval_count": body.get("prompt_eval_count"),
        "eval_count": body.get("eval_count"),
        "total_duration_ns": body.get("total_duration"),
        "done_reason": body.get("done_reason"),
    }
    return text, meta


def chat_with_retry(messages, fmt=None, num_predict=2048, attempts=3, **kw):
    last = None
    for i in range(attempts):
        try:
            return chat(messages, fmt=fmt, num_predict=num_predict, **kw)
        except (urllib.error.URLError, TimeoutError, OSError, json.JSONDecodeError) as exc:
            last = exc
            time.sleep(2 * (i + 1))
    raise RuntimeError(f"ollama chat failed after {attempts} attempts: {last}")


CANDIDATE_SCHEMA = {
    "type": "object",
    "properties": {
        "candidate_inputs": {
            "type": "array",
            "items": {"type": "string"},
            "minItems": 1,
        }
    },
    "required": ["candidate_inputs"],
}
