#!/usr/bin/env python3
"""LongCodeZip pilot on the 91-task kit (Step 2 of the comparison workflow).
Compresses the visible masked program of a few tasks at several rates, checks that the
[MASK] line survives (re-inserting it at its original position if not), records token
counts with the scorer tokenizer and wall time. No target model is called.
usage: pilot_compress_v1.py KIT_DIR OUT_DIR [--tasks 10] [--rates 0.9,0.8,0.6,0.4]"""
import argparse, json, pathlib, sys, time, re, hashlib
ap = argparse.ArgumentParser()
ap.add_argument("kit"); ap.add_argument("out")
ap.add_argument("--tasks", type=int, default=10)
ap.add_argument("--rates", default="0.9,0.8,0.6,0.4")
ap.add_argument("--scorer", default="Qwen/Qwen2.5-Coder-7B-Instruct")
ap.add_argument("--device", default="cuda")
ap.add_argument("--importance_beta", type=float, default=0.5)
ap.add_argument("--task_ids", default="")
ap.add_argument("--force_keep", action="store_true", help="pass force_keep_pattern=\"[MASK]\" (patched library)")
a = ap.parse_args()
KIT = pathlib.Path(a.kit); OUT = pathlib.Path(a.out); OUT.mkdir(parents=True, exist_ok=True)
MARKER = "Python program:\n```python\n"; SUFFIX = "\n```\n"
rows = [json.loads(l) for l in open(KIT/"manifest_with_prompts.jsonl")]
by_id = {r["task_id"]: r for r in rows}
if a.task_ids:
    ids = a.task_ids.split(",")
else:
    ids = [json.loads(l)["task_id"] for l in open(KIT/"manifest_pilot6.jsonl")]
    # add tasks with last-third masks, one per node type, then fill up
    for nt in ("If", "For", "While"):
        for r in rows:
            if r["task_id"] not in ids and r["node_type"] == nt and str(r["mask_position_bin"]).startswith("last"):
                ids.append(r["task_id"]); break
    for r in rows:
        if len(ids) >= a.tasks: break
        if r["task_id"] not in ids: ids.append(r["task_id"])
ids = ids[:a.tasks]
print("pilot tasks:", ids, flush=True)

from longcodezip import LongCodeZip
t0 = time.time()
comp = LongCodeZip(model_name=a.scorer, device_map=a.device)
print(f"scorer loaded in {time.time()-t0:.1f}s", flush=True)
tok = comp.tokenizer
OMIT = re.compile(r"^\s*#\s*\.\.\.\s*$")

def split_prompt(p):
    i = p.index(MARKER) + len(MARKER); j = p.rindex(SUFFIX)
    return p[:i], p[i:j], p[j:]

def reinsert_mask(orig, comp_code, mask_line):
    """Map compressed lines back to original line indices; ensure the mask line is present
    at its original relative position. Returns (code, was_present, n_unmapped)."""
    ol = orig.split("\n"); cl = comp_code.split("\n")
    m = next(i for i, l in enumerate(ol) if "[MASK]" in l)
    if any("[MASK]" in l for l in cl):
        return comp_code, True, 0
    idx = []; p = 0; unmapped = 0
    for l in cl:
        if not l.strip() or OMIT.match(l):
            idx.append(None); continue
        q = next((k for k in range(p, len(ol)) if ol[k] == l), None)
        if q is None:
            unmapped += 1; idx.append(None)
        else:
            idx.append(q); p = q + 1
    pos = len(cl)
    for k, q in enumerate(idx):
        if q is not None and q > m:
            pos = k; break
    cl.insert(pos, mask_line)
    return "\n".join(cl), False, unmapped


def enclosing_stats(orig, comp):
    ol = orig.split("\n"); cl = set(comp.split("\n"))
    m = next(i for i, l in enumerate(ol) if "[MASK]" in l)
    ind = len(ol[m]) - len(ol[m].lstrip()); enc = []
    for k in range(m - 1, -1, -1):
        l = ol[k]
        if not l.strip(): continue
        i = len(l) - len(l.lstrip())
        if i < ind and l.rstrip().endswith(":"): enc.append(l); ind = i
        if i == 0: break
    nb = [l for l in ol[max(0, m - 2):m] + ol[m + 1:m + 3] if l.strip()]
    return len(enc), sum(1 for e in enc if e in cl), len(nb), sum(1 for l in nb if l in cl)

rates = [float(x) for x in a.rates.split(",")]
log = []
for tid in ids:
    r = by_id[tid]
    prompt = pathlib.Path(r["final_prompt_path"]).read_text(encoding="utf-8")
    pre, vis, suf = split_prompt(prompt)
    assert vis.count("[MASK]") == 1, tid
    mask_line = next(l for l in vis.split("\n") if "[MASK]" in l)
    query = pre[:pre.index("Python program:")].strip()     # full instruction + statement
    n_chunks = len(comp.split_code_by_functions(vis, language="python"))
    orig_tok = len(tok.encode(vis))
    for rate in rates:
        t1 = time.time()
        res = comp.compress_code_file(code=vis, query=query, instruction="", rate=rate,
                                      language="python", rank_only=False, fine_ratio=None,
                                      importance_beta=a.importance_beta, use_knapsack=True,
                                      repeat_instruction_at_end=False, **({"force_keep_pattern": "[MASK]"} if a.force_keep else {}))
        dt = time.time() - t1
        code = res["compressed_code"]
        fixed, present, unmapped = reinsert_mask(vis, code, mask_line)
        d = OUT / tid / f"rate_{rate:.2f}"; d.mkdir(parents=True, exist_ok=True)
        (d/"compressed_raw.py").write_text(code, encoding="utf-8")
        (d/"visible_code_compressed.py").write_text(fixed, encoding="utf-8")
        (d/"prompt.txt").write_text(pre + fixed + suf, encoding="utf-8")
        (d/"result.json").write_text(json.dumps({k: v for k, v in res.items() if k not in ("original_code","compressed_code","compressed_prompt","compressed_chunks")}, default=str, indent=1))
        rec = dict(task_id=tid, node_type=r["node_type"], pos=r["mask_position_bin"], rate=rate,
                   n_function_chunks=n_chunks, orig_lines=vis.count("\n")+1, comp_lines=fixed.count("\n")+1,
                   orig_tokens_scorer=orig_tok, comp_tokens_scorer=len(tok.encode(fixed)),
                   lib_original_tokens=res["original_tokens"], lib_compressed_tokens=res["compressed_tokens"],
                   lib_ratio=round(res["compression_ratio"], 4),
                   measured_keep=round(len(tok.encode(fixed))/orig_tok, 4),
                   mask_present=present, mask_reinserted=not present, unmapped_lines=unmapped,
                   selected_functions=len(res["selected_functions"]), seconds=round(dt, 2), force_keep=a.force_keep)
        rec["enc_total"], rec["enc_kept"], rec["nb_total"], rec["nb_kept"] = enclosing_stats(vis, fixed)
        log.append(rec)
        print(json.dumps(rec), flush=True)
with (OUT/"pilot_log.jsonl").open("w") as f:
    for rec in log: f.write(json.dumps(rec) + "\n")
print("PILOT DONE", flush=True)
