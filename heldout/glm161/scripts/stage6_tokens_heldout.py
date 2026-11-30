#!/usr/bin/env python3
"""STAGE 6 (held-out) -- token counts of the NEW multi-category TMEB sets on the held-out tasks with the family's own counting mechanism
(ablation_dataset_bench_<DS>/token_counts_v1 count script, as in the Section 5.2 study). LongCodeZip counts were taken at compression time
(compression_log_<fam>.jsonl: target_visible_tokens). usage: stage6_tokens_heldout.py <fam>. Writes token_counts/heldout_ablated_tokens_<fam>.csv."""
import argparse, csv, hashlib, json, os, sys
from pathlib import Path
ap = argparse.ArgumentParser(); ap.add_argument("fam"); C = Path("<SERVER_ROOT>")
ap.add_argument("--anthropic-env", default=str(C / "dataset/configs/secrets/claude.env")); ap.add_argument("--openai-env", default=str(C / "dataset/configs/secrets/gpt.env"))
args = ap.parse_args(); fam = args.fam; DS = {"qwen": "qwen205", "claude": "claude309", "gpt": "gpt200", "glm": "glm161"}[fam]
TC = C / f"ablation_dataset_bench_{DS}/token_counts_v1"; NEW = C / f"heldout_{DS}_v1"
sys.dont_write_bytecode = True; sys.path.insert(0, str(TC / "scripts"))
import importlib; CT = importlib.import_module(f"count_bench_{DS}_ablation_tokens_v1")
def sha(t): return hashlib.sha256(t.encode("utf-8")).hexdigest()
held = [l.strip() for l in (NEW / "selection/heldout_task_ids.txt").read_text().splitlines() if l.strip()]
sets = json.loads((NEW / "selection/tmeb_subsets.json").read_text())[fam]
counter, meta = CT.build_counter(fam, args); print("counter:", meta.get("tokenizer_or_counting_mechanism"), flush=True)
rel = {}
for r in csv.DictReader((TC / "results/ablation_token_counts_long.csv").open()):
    if r["model_family"] == fam and r["count_success"] == "True": rel[(r["ablation_variant"], r["task_id"])] = int(r["ablated_token_count"])
keys = sorted(rel)
if fam not in ("qwen", "glm"):
    seen = set(); pick = []
    for k in keys:
        if k[0] not in seen: seen.add(k[0]); pick.append(k)
    keys = pick
ok = sum(1 for (v, t) in keys if counter((C / f"ablation_dataset_bench_{DS}/datasets" / v / t / "visible_code_ablated.py").read_text(encoding="utf-8")) == rel[(v, t)])
print("mechanism validation vs released counts: %d/%d" % (ok, len(keys)), flush=True)
if ok != len(keys): sys.exit("counting mechanism does not reproduce the released numbers")
CK = NEW / "token_counts/heldout_token_checkpoint.jsonl"; done = {}
if CK.exists():
    for l in CK.read_text().splitlines():
        if l.strip(): d = json.loads(l); done[d["sha256"]] = d["tokens"]
rows = []
with CK.open("a", encoding="utf-8") as ck:
    for s in sets:
        for t in held:
            text = (NEW / "datasets" / s / t / "visible_code_ablated.py").read_text(encoding="utf-8"); h = sha(text)
            if h not in done:
                n = counter(text); assert isinstance(n, int) and n > 0; ck.write(json.dumps(dict(family=fam, sha256=h, tokens=n)) + "\n"); ck.flush(); os.fsync(ck.fileno()); done[h] = n
            rows.append(dict(fam=fam, set=s, task=t, ablated_tokens=done[h]))
        print("  %s counted (%d tasks)" % (s, len(held)), flush=True)
with (NEW / "token_counts" / f"heldout_ablated_tokens_{fam}.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["fam", "set", "task", "ablated_tokens"]); w.writeheader(); w.writerows(rows)
print("STAGE6 HELDOUT TOKENS DONE", fam, len(rows))
