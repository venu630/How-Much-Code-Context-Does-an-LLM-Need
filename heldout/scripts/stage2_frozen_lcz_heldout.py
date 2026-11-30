#!/usr/bin/env python3
"""STAGE 2 (held-out) -- LongCodeZip compression of one family's HELD-OUT programs at the rates FROZEN from the common-95 calibration
(longcodezip_bench95_v1/selection/calibrated_rates_<fam>.csv, one rate per error budget 5/7/11/19/41/71 pp). No calibration here: the
rate was chosen on the 95 common problems and is applied unchanged, exactly as the TMEB selection is. Same library call as the common-95
study (patched LongCodeZip, force_keep_pattern=[MASK], importance_beta 0.5, knapsack), same mask re-insertion, same target-model counter
(mechanism of ablation_dataset_bench_<DS>/token_counts_v1). usage: stage2_frozen_lcz_heldout.py <fam> [--dry]
Outputs: datasets/lcz_<fam>_bXX/<tid>/{visible_code_compressed.py,prompt.txt,lcz_result.json}, compression/compression_log_<fam>.jsonl,
compression/configurations_<fam>.csv, selection/frozen_rates_<fam>.csv (achieved held-out reduction vs the in-sample numbers)."""
import argparse, csv, hashlib, json, os, pathlib, re, shutil, sys, time
from datetime import datetime, timezone
ap = argparse.ArgumentParser(); ap.add_argument("fam", choices=["qwen", "claude", "gpt", "glm"]); ap.add_argument("--scorer", default="Qwen/Qwen2.5-Coder-7B-Instruct")
ap.add_argument("--device", default="auto"); ap.add_argument("--importance_beta", type=float, default=0.5); ap.add_argument("--dry", action="store_true")
a = ap.parse_args(); fam = a.fam
DS = {"qwen": "qwen205", "claude": "claude309", "gpt": "gpt200", "glm": "glm161"}[fam]
C = pathlib.Path("<SERVER_ROOT>")
KIT = C / f"solved_kit_bench_{DS}"; OUT = C / f"heldout_{DS}_v1"; TC = C / f"ablation_dataset_bench_{DS}/token_counts_v1"; OLD = C / "longcodezip_bench95_v1"
MARKER = "Python program:\n```python\n"; SUFFIX = "\n```\n"; VISIBLE_FILENAME = "visible_code_compressed.py"; PROMPT_FILENAME = "prompt.txt"; OMIT = re.compile(r"^\s*#\s*\.\.\.\s*$")
held = [l.strip() for l in (OUT / "selection/heldout_task_ids.txt").read_text().splitlines() if l.strip()]; N = len(held)
def sha(t): return hashlib.sha256(t.encode("utf-8")).hexdigest()
def write_verified(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f: f.write(text); f.flush(); os.fsync(f.fileno())
    if path.read_text(encoding="utf-8") != text: raise RuntimeError("read-back mismatch %s" % path)
    return sha(text)
def log(msg): print("[%s] %s" % (datetime.now(timezone.utc).strftime("%H:%M:%S"), msg), flush=True)
rows = {json.loads(l)["task_id"]: json.loads(l) for l in open(KIT / "manifest_with_prompts.jsonl") if l.strip()}
base = {}
for tid in held:
    r = rows[tid]; p = pathlib.Path(r["final_prompt_path"]).read_text(encoding="utf-8"); assert p.count(MARKER) == 1 and p.endswith(SUFFIX), tid
    i = p.index(MARKER) + len(MARKER); j = p.rindex(SUFFIX); vis = p[i:j]; assert vis.count("[MASK]") == 1, tid
    base[tid] = dict(prompt=p, prefix=p[:i], suffix=p[j:], visible=vis, prompt_path=r["final_prompt_path"], query=p[:p.index("Python program:")].strip(),
                     mask_line=next(l for l in vis.split("\n") if "[MASK]" in l), row=r)
tids = sorted(base); assert len(tids) == N
def reinsert_mask(orig, comp_code, mask_line):
    ol = orig.split("\n"); cl = comp_code.split("\n"); m = next(i for i, l in enumerate(ol) if "[MASK]" in l)
    if any("[MASK]" in l for l in cl): return comp_code, True, 0
    idx = []; p = 0; unmapped = 0
    for l in cl:
        if not l.strip() or OMIT.match(l): idx.append(None); continue
        q = next((k for k in range(p, len(ol)) if ol[k] == l), None)
        if q is None: unmapped += 1; idx.append(None)
        else: idx.append(q); p = q + 1
    pos = len(cl)
    for k, q in enumerate(idx):
        if q is not None and q > m: pos = k; break
    cl.insert(pos, mask_line); return "\n".join(cl), False, unmapped
def enclosing_stats(orig, comp):
    ol = orig.split("\n"); cl = set(comp.split("\n")); m = next(i for i, l in enumerate(ol) if "[MASK]" in l)
    ind = len(ol[m]) - len(ol[m].lstrip()); enc = []
    for k in range(m - 1, -1, -1):
        l = ol[k]
        if not l.strip(): continue
        i = len(l) - len(l.lstrip())
        if i < ind and l.rstrip().endswith(":"): enc.append(l); ind = i
        if i == 0: break
    nb = [l for l in ol[max(0, m - 2):m] + ol[m + 1:m + 3] if l.strip()]
    return len(enc), sum(1 for e in enc if e in cl), len(nb), sum(1 for l in nb if l in cl)
def load_env(path):
    for line in pathlib.Path(path).read_text().splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.split("=", 1); os.environ.setdefault(k.strip().removeprefix("export ").strip(), v.strip().strip('"'))
def counter(fam):
    if fam in ("qwen", "glm"):
        cfg = json.loads((TC / "configs" / f"{fam}_tokenizer.json").read_text())
        from transformers import AutoTokenizer
        try: tok = AutoTokenizer.from_pretrained(cfg["identifier"], revision=cfg["revision"], local_files_only=True)
        except Exception: tok = AutoTokenizer.from_pretrained(cfg["identifier"], revision=cfg["revision"], local_files_only=True, cache_dir=os.path.expanduser("~/.cache/huggingface/hub"))
        return (lambda t: len(tok.encode(t, add_special_tokens=False))), cfg["mechanism"], cfg["identifier"] + "@" + cfg["revision"][:12]
    if fam == "claude":
        cfg = json.loads((TC / "configs/claude_token_counter.json").read_text()); load_env(cfg["credential_file"])
        import anthropic; an = anthropic.Anthropic(api_key=os.environ[cfg["credential_variable"]])
        return (lambda t: an.messages.count_tokens(model=cfg["model_identifier"], messages=[{"role": "user", "content": t}]).input_tokens), cfg["mechanism"], cfg["model_identifier"]
    if fam == "gpt":
        cfg = json.loads((TC / "configs/gpt_token_counter.json").read_text()); load_env(cfg["credential_file"])
        import openai; oa = openai.OpenAI()
        return (lambda t: oa.responses.input_tokens.count(model=cfg["model_identifier"], input=t).input_tokens), cfg["mechanism"], cfg["model_identifier"]
    raise ValueError(fam)
count_raw, MECH, IDENT = counter(fam); log("counter %s: %s %s" % (fam, MECH, IDENT))
CK = OUT / "token_counts" / f"frozen_token_checkpoint_{fam}.jsonl"; CK.parent.mkdir(exist_ok=True); done = {}
if CK.exists():
    for l in CK.read_text().splitlines():
        if l.strip(): d = json.loads(l); done[d["sha256"]] = d["tokens"]
ckf = CK.open("a", encoding="utf-8")
def cnt(text):
    k = sha(text)
    if k in done: return done[k]
    n = count_raw(text); assert isinstance(n, int) and n > 0
    ckf.write(json.dumps(dict(family=fam, payload="visible", sha256=k, tokens=n)) + "\n"); ckf.flush(); done[k] = n; return n
bv = {r["task_id"]: int(r[f"{fam}_tokens"]) for r in csv.DictReader((TC / "results/baseline_validation.csv").open()) if r["task_id"] in base}; assert len(bv) == N
B = sum(bv.values())
repro = sum(1 for t in tids if cnt((KIT / "dataset/tasks" / t / "masked.py").read_text(encoding="utf-8")) == bv[t])
log("held-out tasks %d; baseline visible recount reproduces frozen counts: %d/%d (B=%d)" % (N, repro, N, B))
if fam in ("qwen", "glm") and repro != N: raise SystemExit("tokenizer mechanism mismatch")
frozen = list(csv.DictReader((OLD / "selection" / f"calibrated_rates_{fam}.csv").open())); assert len(frozen) == 6 and [int(r["budget"]) for r in frozen] == [5, 7, 11, 19, 41, 71]
if a.dry: log("dry: would compress %d tasks at frozen rates %s" % (N, [(r["budget"], r["calibrated_rate"]) for r in frozen])); sys.exit(0)
scorer = None
def get_scorer():
    global scorer, stok
    if scorer is None:
        from longcodezip import LongCodeZip
        import inspect
        assert "force_keep_pattern" in inspect.signature(LongCodeZip.compress_code_file).parameters, "library not patched"
        t0 = time.time(); scorer = LongCodeZip(model_name=a.scorer, device_map=a.device); stok = scorer.tokenizer; log("scorer loaded in %.1fs" % (time.time() - t0))
    return scorer
def compress_all(rate, cfgname, tdir, meta):
    comp = get_scorer(); recs = []; tv = 0
    for tid in tids:
        b = base[tid]; d = tdir / tid; t1 = time.time()
        res = comp.compress_code_file(code=b["visible"], query=b["query"], instruction="", rate=rate, language="python", rank_only=False, fine_ratio=None,
                                      importance_beta=a.importance_beta, use_knapsack=True, repeat_instruction_at_end=False, force_keep_pattern="[MASK]")
        dt = time.time() - t1
        fixed, present, unmapped = reinsert_mask(b["visible"], res["compressed_code"], b["mask_line"]); assert fixed.count("[MASK]") == 1, (cfgname, tid)
        prompt = b["prefix"] + fixed + b["suffix"]
        code_sha = write_verified(d / VISIBLE_FILENAME, fixed); prompt_sha = write_verified(d / PROMPT_FILENAME, prompt)
        (d / "lcz_result.json").write_text(json.dumps({k: v for k, v in res.items() if k not in ("original_code", "compressed_prompt", "compressed_chunks")}, indent=1, default=str))
        et, ek, nt, nk = enclosing_stats(b["visible"], fixed); v = cnt(fixed); tv += v
        rec = dict(config=cfgname, kind="frozen", requested_rate=rate, matched_model=fam, matched_budget_pp=meta["budget_pp"], tmeb_set=meta["tmeb_set"],
                   tmeb_measured_reduction=meta["tmeb_measured_reduction"], tmeb_beta=meta["tmeb_beta"], insample_achieved_reduction=meta["insample_achieved"], insample_unreachable=meta["unreachable"],
                   task_id=tid, node_type=b["row"]["node_type"], mask_position_bin=b["row"]["mask_position_bin"],
                   n_function_chunks=len(comp.split_code_by_functions(b["visible"], language="python")), selected_functions=len(res["selected_functions"]),
                   orig_lines=b["visible"].count("\n") + 1, comp_lines=fixed.count("\n") + 1, orig_tokens_scorer=len(stok.encode(b["visible"])), comp_tokens_scorer=len(stok.encode(fixed)),
                   lib_original_tokens=res["original_tokens"], lib_compressed_tokens=res["compressed_tokens"], lib_ratio=round(res["compression_ratio"], 4),
                   mask_present=present, mask_reinserted=not present, unmapped_lines=unmapped, enc_total=et, enc_kept=ek, nb_total=nt, nb_kept=nk,
                   compression_seconds=round(dt, 3), bytes_before=len(b["visible"]), bytes_after=len(fixed), baseline_prompt_path=b["prompt_path"],
                   baseline_full_prompt_sha256=sha(b["prompt"]), baseline_visible_code_sha256=sha(b["visible"]), compressed_visible_code_sha256=code_sha,
                   compressed_full_prompt_sha256=prompt_sha, visible_code_path=str(d / VISIBLE_FILENAME), prompt_path=str(d / PROMPT_FILENAME),
                   baseline_visible_tokens_target=bv[tid], target_visible_tokens=v, ts=datetime.now(timezone.utc).isoformat())
        rec["measured_keep_scorer"] = round(rec["comp_tokens_scorer"] / rec["orig_tokens_scorer"], 4)
        recs.append(rec)
    return tv, recs
LOGF = (OUT / "compression" / f"compression_log_{fam}.jsonl").open("a", encoding="utf-8"); cfg_rows = []; out_rows = []
for m in frozen:
    bb = int(m["budget"]); rate = float(m["calibrated_rate"]); cfgname = "lcz_%s_b%02d" % (fam, bb)
    meta = dict(budget_pp=bb, tmeb_set=m["set"], tmeb_measured_reduction=float(m["meas_T"]), tmeb_beta=m["beta"], insample_achieved=float(m["achieved_reduction_visible_pct"]), unreachable=m["unreachable"])
    dst = OUT / "datasets" / cfgname
    if (OUT / "compression" / ("done_%s" % cfgname)).exists(): log("%s already compressed" % cfgname); continue
    if dst.exists(): shutil.rmtree(dst)
    log("=== %s frozen rate %.4f (in-sample target %.4f, achieved %.4f%s)" % (cfgname, rate, meta["tmeb_measured_reduction"], meta["insample_achieved"], " UNREACHABLE" if m["unreachable"] == "True" else ""))
    t2 = time.time(); tv, recs = compress_all(rate, cfgname, dst, meta); red = round(100.0 * (B - tv) / B, 4)
    for rec in recs: LOGF.write(json.dumps(dict(rec, heldout_reduction_visible_pct=red)) + "\n")
    LOGF.flush(); os.fsync(LOGF.fileno()); (OUT / "compression" / ("done_%s" % cfgname)).write_text(datetime.now(timezone.utc).isoformat() + "\n")
    cfg_rows.append(dict(config=cfgname, kind="frozen", rate=rate, model=fam, budget_pp=bb, tmeb_set=m["set"], tmeb_measured_reduction=m["meas_T"], tmeb_beta=m["beta"]))
    out_rows.append(dict(model=fam, budget=bb, beta=m["beta"], set=m["set"], frozen_rate=rate, insample_target_reduction=m["meas_T"], insample_achieved_reduction=m["achieved_reduction_visible_pct"],
                         insample_unreachable=m["unreachable"], heldout_tasks=N, heldout_baseline_tokens=B, heldout_compressed_tokens=tv, heldout_reduction_visible_pct=red,
                         mask_reinserted=sum(1 for r in recs if r["mask_reinserted"]), mean_keep_scorer=round(sum(r["measured_keep_scorer"] for r in recs) / N, 4), seconds=round(time.time() - t2, 1), counter=MECH))
    log("  %s done in %.0fs: held-out reduction %.4f%% (in-sample %.4f%%); mask reinserted %d" % (cfgname, time.time() - t2, red, meta["insample_achieved"], out_rows[-1]["mask_reinserted"]))
if cfg_rows:
    with (OUT / "compression" / f"configurations_{fam}.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(cfg_rows[0].keys())); w.writeheader(); w.writerows(cfg_rows)
    with (OUT / "selection" / f"frozen_rates_{fam}.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys())); w.writeheader(); w.writerows(out_rows)
log("FROZEN DONE %s configs=%d" % (fam, len(cfg_rows)))
