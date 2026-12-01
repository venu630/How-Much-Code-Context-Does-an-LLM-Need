#!/usr/bin/env python3
"""
benchmark_1212 step 6: generate completions for the 1,212 masked programs with the four run-1 model configurations.
Ported from empirical_*_final91*/scripts/generate_common_emp_v1.py (adapters copied; the kit's own call functions are reused):
  qwen   -> llamaserver_client_v2.call_llamaserver      (direct llama-server, port 11600, prompt cache off;
            client copied from empirical_qwen_final91_nocache_v1/scripts, which checks timings.cache_n == 0)
  glm    -> llamaserver_client_glm_v2.call_llamaserver  (direct llama-server, port 11601, prompt cache off;
            client copied from empirical_glm_final91_nocache_v1/scripts)
  claude -> common_solved_kit_final91/scripts/generate_claude.py call_claude (anthropic SDK, run-1 settings)
  gpt    -> common_solved_kit_final91/scripts/generate_gpt.py    call_openai (openai SDK, run-1 settings)
Config: configs/<fam>_1212.json = verbatim copy of the reference empirical config with 'experiment' renamed.
Sequential, concurrency 1, resumable (skips units whose two output files exist).
Usage: python generate_1212.py --family qwen [--dry-run] [--limit N] [--env-file ...] [--force]
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, os, sys, time
from datetime import datetime, timezone
from pathlib import Path

C = Path("<SERVER_ROOT>")
ROOT = C / "benchmark_1212_v1"
KIT = C / "common_solved_kit_final91" / "scripts"
LLAMA = ROOT / "scripts"   # client copies (see header)
REFERENCE_CONFIG = {
    "qwen": C / "empirical_qwen_final91_nocache_v1/configs/qwen_empirical.json",
    "glm": C / "empirical_glm_final91_nocache_v1/configs/glm_empirical.json",
    "claude": C / "empirical_claude_final91_v1/configs/claude_empirical.json",
    "gpt": C / "empirical_gpt_final91_v1/configs/gpt_empirical.json",
    "devstral": ROOT / "configs/devstral_reference.json",   # added 2026-11-14: Devstral 2 123B Q4_K_M, port 11602
}
FROZEN_KEYS = ["model_identifier", "model_version_tag", "quantization", "api_provider", "api_endpoint", "generation_parameters",
               "max_output_tokens", "api_timeout_seconds", "concurrency", "server_environment", "credentials"]

def now_iso(): return datetime.now(timezone.utc).isoformat()
def sha256_file(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def sent_value(config, name): return config["generation_parameters"][name]["sent"]
def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
def load_secret_env(path, required):
    for line in Path(path).read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line: continue
        if line.startswith("export "): line = line[7:].strip()
        k, v = line.split("=", 1); os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))
    return {k: ("set" if k in os.environ else "MISSING") for k in required}

def make_config(fam):
    ref = REFERENCE_CONFIG[fam]; config = json.loads(ref.read_text())
    config["experiment"] = "benchmark_1212_v1"; config["reference_config"] = str(ref); config["reference_config_sha256"] = sha256_file(ref)
    config["experiment_kind"] = "baseline completions on the 1,212 one-source-per-problem programs (benchmark_1212_v1), run-1 settings"
    out = ROOT / "configs" / f"{fam}_1212.json"; out.parent.mkdir(exist_ok=True); config["_config_path"] = str(out)
    out.write_text(json.dumps(config, indent=2, ensure_ascii=False))
    refc = json.loads(ref.read_text())
    for k in FROZEN_KEYS:
        assert config.get(k) == refc.get(k), f"frozen block {k} differs"
    return config

def _qwen_adapter(config, opts):
    ls = load_module(LLAMA / "llamaserver_client_v2.py", "llamaserver_client_v2")
    args = argparse.Namespace(model=config["model_identifier"], ollama_api_url=config["api_endpoint"],
        temperature=sent_value(config, "temperature"), seed=sent_value(config, "seed"), top_k=sent_value(config, "top_k"),
        top_p=sent_value(config, "top_p"), num_predict=sent_value(config, "num_predict"), num_ctx=sent_value(config, "num_ctx"),
        api_timeout=config["api_timeout_seconds"])
    return (lambda prompt: ls.call_llamaserver(prompt, args)), args, (lambda: ls.preflight(config))

def _glm_adapter(config, opts):
    ls = load_module(LLAMA / "llamaserver_client_glm_v2.py", "llamaserver_client_glm_v2")
    args = argparse.Namespace(model=config["model_identifier"], ollama_api_url=config["api_endpoint"],
        temperature=sent_value(config, "temperature"), seed=sent_value(config, "seed"), top_k=sent_value(config, "top_k"),
        top_p=sent_value(config, "top_p"), num_predict=sent_value(config, "num_predict"), num_ctx=sent_value(config, "num_ctx"),
        api_timeout=config["api_timeout_seconds"])
    return (lambda prompt: ls.call_llamaserver(prompt, args)), args, (lambda: ls.preflight(config))

def _claude_adapter(config, opts):
    module = load_module(KIT / "generate_claude.py", "kit_generate_claude"); module.CONFIG = config
    cred = config["credentials"]; status = load_secret_env(opts.env_file or cred["secret_file"], [cred["env_var"]])
    resolved = os.environ.get(cred["model_env_var"], config["model_identifier"])
    if resolved != config["model_identifier"]: raise RuntimeError(f"model mismatch {resolved!r} != {config['model_identifier']!r}")
    args = argparse.Namespace(model=config["model_identifier"], temperature=sent_value(config, "temperature"), max_tokens=sent_value(config, "max_tokens"))
    client = module.Anthropic(api_key=os.environ[cred["env_var"]])
    return (lambda prompt: module.call_claude(client, prompt, args)), args, (lambda: {"credential": status, "model_env_var_resolved": resolved})

def _gpt_adapter(config, opts):
    module = load_module(KIT / "generate_gpt.py", "kit_generate_gpt"); module.CONFIG = config
    cred = config["credentials"]; status = load_secret_env(opts.env_file or cred["secret_file"], [cred["env_var"]])
    resolved = os.environ.get(cred["model_env_var"], config["model_identifier"])
    if resolved != config["model_identifier"]: raise RuntimeError(f"model mismatch {resolved!r} != {config['model_identifier']!r}")
    args = argparse.Namespace(model=config["model_identifier"], temperature=sent_value(config, "temperature"), top_p=sent_value(config, "top_p"),
        seed=sent_value(config, "seed"), max_completion_tokens=sent_value(config, "max_completion_tokens"), api_timeout=config["api_timeout_seconds"])
    client = module.OpenAI()
    return (lambda prompt: module.call_openai(client, prompt, args)), args, (lambda: {"credential": status, "model_env_var_resolved": resolved})

def _devstral_adapter(config, opts):
    ls = load_module(LLAMA / "llamaserver_client_devstral.py", "llamaserver_client_devstral")
    args = argparse.Namespace(model=config["model_identifier"], ollama_api_url=config["api_endpoint"],
        temperature=sent_value(config, "temperature"), seed=sent_value(config, "seed"), top_k=sent_value(config, "top_k"),
        top_p=sent_value(config, "top_p"), num_predict=sent_value(config, "num_predict"), num_ctx=sent_value(config, "num_ctx"),
        api_timeout=config["api_timeout_seconds"])
    return (lambda prompt: ls.call_llamaserver(prompt, args)), args, (lambda: ls.preflight(config))

ADAPTERS = {"qwen": _qwen_adapter, "glm": _glm_adapter, "claude": _claude_adapter, "gpt": _gpt_adapter, "devstral": _devstral_adapter}
FIELDS = {"qwen": ["temperature", "seed", "top_k", "top_p", "num_ctx", "num_predict"], "glm": ["temperature", "seed", "top_k", "top_p", "num_ctx", "num_predict"],
          "claude": ["temperature", "max_tokens"], "gpt": ["temperature", "top_p", "seed", "max_completion_tokens"],
          "devstral": ["temperature", "seed", "top_k", "top_p", "num_ctx", "num_predict"]}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--family", required=True, choices=list(ADAPTERS)); ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--limit", type=int, default=0); ap.add_argument("--pids", default=""); ap.add_argument("--env-file", default=None); ap.add_argument("--force", action="store_true")
    opts = ap.parse_args(); fam = opts.family
    config = make_config(fam); call, args, preflight = ADAPTERS[fam](config, opts)
    rows = [json.loads(l) for l in (ROOT / "prompts_manifest.jsonl").open(encoding="utf-8")]
    if opts.pids: want = set(opts.pids.split(",")); rows = [r for r in rows if r["problem_id"] in want]
    if opts.limit: rows = rows[: opts.limit]
    gen_dir = ROOT / "generation" / fam; gen_dir.mkdir(parents=True, exist_ok=True)
    pf = preflight(); print(f"[preflight] {json.dumps(pf, default=str)[:400]}", flush=True)
    pending = [r for r in rows if not ((gen_dir / r["task_id"] / "raw_completion.txt").exists() and (gen_dir / r["task_id"] / "generation_metadata.json").exists()) or opts.force]
    print(f"[info] family {fam} model {config['model_identifier']} units {len(rows)} pending {len(pending)}", flush=True)
    if opts.dry_run: return
    log = (ROOT / "logs" / f"generation_{fam}.jsonl").open("a", encoding="utf-8"); n_err = 0; t_all = time.time()
    for i, r in enumerate(pending, 1):
        d = gen_dir / r["task_id"]; d.mkdir(exist_ok=True)
        if sha256_file(r["prompt_path"]) != r["prompt_sha256"]: raise RuntimeError(f"{r['task_id']}: prompt digest mismatch")
        prompt = Path(r["prompt_path"]).read_text(encoding="utf-8")
        try:
            raw, timing = call(prompt); status = "generated"
        except Exception as e:
            raw, timing, status = "", {"error": f"{type(e).__name__}: {str(e)[:500]}"}, "error"; n_err += 1
        if status == "generated": (d / "raw_completion.txt").write_text(raw, encoding="utf-8")
        meta = {"experiment": "benchmark_1212_v1", "task_id": r["task_id"], "problem_id": r["problem_id"], "node_type": r["node_type"],
                "mask_position_bin": r["mask_position_bin"], "model_family": fam, "model": args.model, "model_identifier": config["model_identifier"],
                "prompt_path": r["prompt_path"], "prompt_sha256": r["prompt_sha256"], "raw_completion_path": str(d / "raw_completion.txt"),
                "status": status, "config_path": config["_config_path"], "evaluation_target_path": r["masked_path"],
                "request_parameters": {k: getattr(args, k) for k in FIELDS[fam]}, **timing}
        if status == "generated": (d / "generation_metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
        else: (d / "generation_error.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
        log.write(json.dumps(meta, ensure_ascii=False) + "\n"); log.flush()
        print(f"[{status}] {i}/{len(pending)} {r['task_id']} {timing.get('generation_seconds', timing.get('error', ''))!s:.40} resp={len(raw)} "
              f"elapsed={round(time.time()-t_all)}s", flush=True)
    print(f"[done] family {fam} generated {len(pending)-n_err} errors {n_err} in {round(time.time()-t_all)}s", flush=True)

if __name__ == "__main__":
    main()
