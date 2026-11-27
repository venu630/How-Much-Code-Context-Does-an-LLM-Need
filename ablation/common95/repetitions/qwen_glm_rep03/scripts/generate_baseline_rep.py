#!/usr/bin/env python
"""Local-model repetition study: regenerate the 95 unablated baseline prompts (kit manifest_with_prompts.jsonl) on the
cache-off llama-server through the same client module and config values this root uses for the ablation units
(llamaserver_client_v2 / llamaserver_client_glm_v2; temperature 0, seed 42, top_k 1, top_p 1, 32768 ctx, 2048 tokens,
cache_prompt=false). Output layout = the kit's (<rep_root>/baseline_generation/<family>/<task_id>/raw_completion.txt +
generation_metadata.json); the kit's own dirs are never written. Usage: generate_baseline_rep.py <qwen|glm> [--force]"""
import argparse, importlib, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "scripts"))
import ablation_kit_v1 as ak
fam = sys.argv[1]; force = "--force" in sys.argv[2:]
ls = importlib.import_module("llamaserver_client_v2" if fam == "qwen" else "llamaserver_client_glm_v2")
config = ak.load_config(fam)
KIT = Path("<SERVER_ROOT>/common_solved_kit_bench95_reps")
rows = [json.loads(l) for l in (KIT / "manifest_with_prompts.jsonl").open(encoding="utf-8") if l.strip()]
out = ROOT / "baseline_generation" / fam; out.mkdir(parents=True, exist_ok=True)
args = argparse.Namespace(model=config["model_identifier"], ollama_api_url=config["api_endpoint"],
                          temperature=ak.sent_value(config, "temperature"), seed=ak.sent_value(config, "seed"),
                          top_k=ak.sent_value(config, "top_k"), top_p=ak.sent_value(config, "top_p"),
                          num_predict=ak.sent_value(config, "num_predict"), num_ctx=ak.sent_value(config, "num_ctx"),
                          api_timeout=config["api_timeout_seconds"])
print(f"family: {fam} endpoint: {args.ollama_api_url} decoding: temperature={args.temperature} seed={args.seed} "
      f"top_k={args.top_k} top_p={args.top_p} num_ctx={args.num_ctx} num_predict={args.num_predict} tasks={len(rows)}", flush=True)
with (out / f"{fam}_baseline_rep_index.jsonl").open("a", encoding="utf-8") as index:
    for i, row in enumerate(rows, 1):
        tid = row["task_id"]; d = out / tid; d.mkdir(exist_ok=True)
        raw = d / "raw_completion.txt"; metap = d / "generation_metadata.json"
        if raw.exists() and metap.exists() and not force:
            print(f"[done] {i}/{len(rows)} {tid} status=skipped_existing", flush=True); continue
        try:
            text, tm = ls.call_llamaserver(Path(row["final_prompt_path"]).read_text(encoding="utf-8"), args)
            raw.write_text(text, encoding="utf-8")
            meta = {"task_id": tid, "problem_id": row.get("problem_id"), "node_type": row.get("node_type"),
                    "mask_position_bin": row.get("mask_position_bin"), "model": args.model, "prompt_path": row["final_prompt_path"],
                    "prompt_sha256": row.get("prompt_sha256"), "raw_completion_path": str(raw), "metadata_path": str(metap),
                    "status": "generated", "config_path": config.get("_config_path"), "num_ctx": args.num_ctx,
                    "num_predict": args.num_predict, "temperature": args.temperature, "seed": args.seed, "top_k": args.top_k,
                    "top_p": args.top_p, **tm}
            metap.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
        except Exception as exc:
            meta = {"task_id": tid, "status": "error", "error": f"{type(exc).__name__}:{exc}"}
        index.write(json.dumps(meta, ensure_ascii=False) + "\n"); index.flush()
        print(f"[done] {i}/{len(rows)} {tid} status={meta['status']} response_len={meta.get('response_len')}", flush=True)
