#!/usr/bin/env python3
# PORTED 2026-11-27 for longcodezip_bench95_beta71_v1 (LongCodeZip vs TMEB at 71 pp across beta); experiment-name substitution only.
# PORTED 2026-11-22 for longcodezip_bench95_beta71_v1 (LongCodeZip vs TMEB on the common-95 kit); experiment-name substitution only.
# LOCAL-MODEL REPETITION STUDY local_rep02: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/det_check_v2.py by build_local_rep_roots.py (2026-11-17); mechanical substitutions only, see PORT_LOG.json. Same prompts, settings, server launch, extractor, evaluator and pass criterion as run 1.
"""Determinism check for the cache-off server: send the 95 whitespace prompts through the same client the
pipeline uses (llamaserver_client_glm_v2) and store completions under <out>/<pass>/; compare passes."""
import json, sys
from pathlib import Path
from types import SimpleNamespace
sys.path.insert(0, "<SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_local_rep02/scripts")
import llamaserver_client_glm_v2 as ls
C = Path("<SERVER_ROOT>")
D = C / "ablation_dataset_bench95/datasets/11_no_whitespace_formatting"
OUT = Path(sys.argv[1]) / sys.argv[2]; OUT.mkdir(parents=True, exist_ok=True)
args = SimpleNamespace(ollama_api_url="http://127.0.0.1:11601/completion", temperature=0, seed=42, top_k=1, top_p=1, num_predict=2048, num_ctx=32768, api_timeout=300)
rows = []
for t in sorted(p.name for p in D.iterdir() if p.is_dir()):
    txt, meta = ls.call_llamaserver((D / t / "prompt.txt").read_text(encoding="utf-8"), args)
    (OUT / f"{t}.txt").write_text(txt, encoding="utf-8"); rows.append({"task": t, **meta})
    print(t, meta["llamaserver_tokens_evaluated"], meta["llamaserver_cache_n"], meta["done_reason"], flush=True)
json.dump(rows, open(OUT / "rows.json", "w"), indent=1); print("DONE", sys.argv[2])
