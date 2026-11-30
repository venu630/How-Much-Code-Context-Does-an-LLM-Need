#!/usr/bin/env python3
# PORTED 2026-11-27 for longcodezip_bench95_beta71_v1 (LongCodeZip vs TMEB at 71 pp across beta); experiment-name substitution only.
"""
STAGE 2 (LongCodeZip vs TMEB, common-95) -- compression with the patched LongCodeZip library (force_keep_pattern=[MASK]).

  fixed            : compress the 95 visible programs at the model-independent rates 1.0, 0.9, 0.8, 0.6, 0.4 into
                     datasets/lcz_fixed_<rrr>/ (1.0 is the no-compression control used for the calibration curve only).
  calib <fam>      : for every error budget of selection/matched_rates_tmeb_bench95.csv, CALIBRATE the retention rate so that the
                     measured visible-program reduction, counted with the TARGET model's own tokenizer / counting endpoint
                     (the mechanism of ablation_dataset_bench95/token_counts_v1), equals the measured reduction T* of the
                     budget-aware TMEB set within --tol pp: curve from the fixed compressions, then regula falsi inside the
                     bracketing trials (at most --max_trials); the trial closest to T* is kept. A target at or below the
                     reduction of rate 1.0 plus tol is a baseline-equivalent target: rate 1.0 is used and flagged.
  --dry            : load counters and baseline material, print the curve if the fixed datasets exist, no scorer, no writes.
Token counts only; no target-model generation, no test execution. Every trial is kept under datasets_trials/ for audit.
Outputs: datasets/<config>/<tid>/{visible_code_compressed.py,prompt.txt,lcz_result.json}, compression/compression_log_<fixed|fam>.jsonl,
compression/configurations_<fixed|fam>.csv, selection/calibrated_rates_<fam>.csv, compression/trials_<fam>.jsonl, selection/curve_<fam>.csv.
"""
import argparse, csv, hashlib, json, os, pathlib, re, shutil, sys, time
from datetime import datetime, timezone
ap = argparse.ArgumentParser()
ap.add_argument("phase", choices=["fixed", "calib"]); ap.add_argument("fam", nargs="?", choices=["qwen", "claude", "gpt", "glm"])
ap.add_argument("--scorer", default="Qwen/Qwen2.5-Coder-7B-Instruct"); ap.add_argument("--device", default="auto")
ap.add_argument("--importance_beta", type=float, default=0.5); ap.add_argument("--rates", default="1.0,0.9,0.8,0.6,0.4")
ap.add_argument("--tol", type=float, default=0.25); ap.add_argument("--max_trials", type=int, default=8)
ap.add_argument("--budgets", default="5,7,11,19,41,71"); ap.add_argument("--dry", action="store_true")
a = ap.parse_args()
if a.phase == "calib" and not a.fam: sys.exit("calib needs <fam>")
C = pathlib.Path("<SERVER_ROOT>")
KIT = C / "common_solved_kit_bench95"; OUT = C / "longcodezip_bench95_beta71_v1"; TC = C / "ablation_dataset_bench95/token_counts_v1"
N = 95; MARKER = "Python program:\n```python\n"; SUFFIX = "\n```\n"
VISIBLE_FILENAME = "visible_code_compressed.py"; PROMPT_FILENAME = "prompt.txt"; OMIT = re.compile(r"^\s*#\s*\.\.\.\s*$")
def sha(t): return hashlib.sha256(t.encode("utf-8")).hexdigest()
def write_verified(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f: f.write(text); f.flush(); os.fsync(f.fileno())
    if path.read_text(encoding="utf-8") != text: raise RuntimeError("read-back mismatch %s" % path)
    return sha(text)
def log(msg): print("[%s] %s" % (datetime.now(timezone.utc).strftime("%H:%M:%S"), msg), flush=True)
# ---- baseline material ----
rows = [json.loads(l) for l in open(KIT / "manifest_with_prompts.jsonl") if l.strip()]; assert len(rows) == N
base = {}
for r in rows:
    p = pathlib.Path(r["final_prompt_path"]).read_text(encoding="utf-8"); assert p.count(MARKER) == 1 and p.endswith(SUFFIX), r["task_id"]
    i = p.index(MARKER) + len(MARKER); j = p.rindex(SUFFIX); vis = p[i:j]; assert vis.count("[MASK]") == 1, r["task_id"]
    base[r["task_id"]] = dict(prompt=p, prefix=p[:i], suffix=p[j:], visible=vis, prompt_path=r["final_prompt_path"], query=p[:p.index("Python program:")].strip(),
                              mask_line=next(l for l in vis.split("\n") if "[MASK]" in l), row=r)
tids = sorted(base)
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
# ---- target-model counter (mechanism of token_counts_v1; HF tokenizers with cache fallback because HF_HOME points at the scorer cache) ----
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
for d in ("datasets", "datasets_trials", "compression", "selection", "token_counts", "logs"): (OUT / d).mkdir(parents=True, exist_ok=True)
scorer = None
def get_scorer():
    global scorer, stok
    if scorer is None:
        from longcodezip import LongCodeZip
        import inspect
        assert "force_keep_pattern" in inspect.signature(LongCodeZip.compress_code_file).parameters, "library not patched"
        t0 = time.time(); scorer = LongCodeZip(model_name=a.scorer, device_map=a.device); stok = scorer.tokenizer; log("scorer loaded in %.1fs" % (time.time() - t0))
    return scorer
def compress_all(rate, cfgname, tdir, kind, meta, cnt=None):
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
        et, ek, nt, nk = enclosing_stats(b["visible"], fixed)
        rec = dict(config=cfgname, kind=kind, requested_rate=rate, matched_model=meta.get("model", ""), matched_budget_pp=meta.get("budget_pp", ""),
                   tmeb_set=meta.get("tmeb_set", ""), tmeb_measured_reduction=meta.get("tmeb_measured_reduction", ""), tmeb_beta=meta.get("tmeb_beta", ""),
                   task_id=tid, node_type=b["row"]["node_type"], mask_position_bin=b["row"]["mask_position_bin"],
                   n_function_chunks=len(comp.split_code_by_functions(b["visible"], language="python")), selected_functions=len(res["selected_functions"]),
                   orig_lines=b["visible"].count("\n") + 1, comp_lines=fixed.count("\n") + 1, orig_tokens_scorer=len(stok.encode(b["visible"])), comp_tokens_scorer=len(stok.encode(fixed)),
                   lib_original_tokens=res["original_tokens"], lib_compressed_tokens=res["compressed_tokens"], lib_ratio=round(res["compression_ratio"], 4),
                   mask_present=present, mask_reinserted=not present, unmapped_lines=unmapped, enc_total=et, enc_kept=ek, nb_total=nt, nb_kept=nk,
                   compression_seconds=round(dt, 3), bytes_before=len(b["visible"]), bytes_after=len(fixed), baseline_prompt_path=b["prompt_path"],
                   baseline_full_prompt_sha256=sha(b["prompt"]), baseline_visible_code_sha256=sha(b["visible"]), compressed_visible_code_sha256=code_sha,
                   compressed_full_prompt_sha256=prompt_sha, visible_code_path=str(d / VISIBLE_FILENAME), prompt_path=str(d / PROMPT_FILENAME), ts=datetime.now(timezone.utc).isoformat())
        rec["measured_keep_scorer"] = round(rec["comp_tokens_scorer"] / rec["orig_tokens_scorer"], 4)
        if cnt is not None: v = cnt(fixed); tv += v; rec["target_visible_tokens"] = v
        recs.append(rec)
    return tv, recs
def cfg_fixed(rate): return "lcz_fixed_%03d" % round(rate * 100)
# ================= FIXED =================
if a.phase == "fixed":
    rates = [float(x) for x in a.rates.split(",")]
    if a.dry: log("dry: would compress %d tasks at rates %s" % (N, rates)); sys.exit(0)
    LOGF = (OUT / "compression/compression_log_fixed.jsonl").open("a", encoding="utf-8"); cfg_rows = []
    for rate in rates:
        name = cfg_fixed(rate); kind = "curve" if abs(rate - 1.0) < 1e-9 else "fixed"; dst = OUT / "datasets" / name
        if (OUT / "compression" / ("done_%s" % name)).exists(): log("%s already compressed" % name); cfg_rows.append(dict(config=name, kind=kind, rate=rate, model="", budget_pp="", tmeb_set="", tmeb_measured_reduction="", tmeb_beta="")); continue
        if dst.exists(): shutil.rmtree(dst)
        t2 = time.time(); _, recs = compress_all(rate, name, dst, kind, {})
        for rec in recs: LOGF.write(json.dumps(rec) + "\n")
        LOGF.flush(); os.fsync(LOGF.fileno()); (OUT / "compression" / ("done_%s" % name)).write_text(datetime.now(timezone.utc).isoformat() + "\n")
        cfg_rows.append(dict(config=name, kind=kind, rate=rate, model="", budget_pp="", tmeb_set="", tmeb_measured_reduction="", tmeb_beta=""))
        log("%s rate=%.2f done in %.0fs; mask reinserted %d; mean keep (scorer) %.4f" % (name, rate, time.time() - t2, sum(1 for r in recs if r["mask_reinserted"]), sum(r["measured_keep_scorer"] for r in recs) / N))
    with (OUT / "compression/configurations_fixed.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(cfg_rows[0].keys())); w.writeheader(); w.writerows(cfg_rows)
    log("FIXED DONE"); sys.exit(0)
# ================= CALIB =================
fam = a.fam
count_raw, MECH, IDENT = counter(fam); log("counter %s: %s %s" % (fam, MECH, IDENT))
CK = OUT / "token_counts" / f"calib_token_checkpoint_{fam}.jsonl"; done = {}
if CK.exists():
    for l in CK.read_text().splitlines():
        if l.strip(): d = json.loads(l); done[d["sha256"]] = d["tokens"]
ckf = CK.open("a", encoding="utf-8")
def cnt(text):
    k = sha(text)
    if k in done: return done[k]
    n = count_raw(text); assert isinstance(n, int) and n > 0
    ckf.write(json.dumps(dict(family=fam, payload="visible", sha256=k, tokens=n)) + "\n"); ckf.flush(); done[k] = n; return n
bv = {r["task_id"]: int(r[f"{fam}_tokens"]) for r in csv.DictReader((TC / "results/baseline_validation.csv").open())}; assert len(bv) == N
B = sum(bv.values())
Bref = {r["model_family"]: int(r["sum_baseline_tokens"]) for r in csv.DictReader((TC / "results/category_token_summary.csv").open())}
assert B == Bref[fam], (B, Bref[fam])
repro = sum(1 for t in tids if cnt((KIT / "dataset/tasks" / t / "masked.py").read_text(encoding="utf-8")) == bv[t])
log("baseline visible recount reproduces frozen counts: %d/%d (B=%d)" % (repro, N, B))
if fam in ("qwen", "glm") and repro != N: raise SystemExit("tokenizer mechanism mismatch")
fixed_cfgs = list(csv.DictReader((OUT / "compression/configurations_fixed.csv").open())) if (OUT / "compression/configurations_fixed.csv").exists() else []
curve = []
for c in fixed_cfgs:
    tv = sum(cnt((OUT / "datasets" / c["config"] / t / VISIBLE_FILENAME).read_text(encoding="utf-8")) for t in tids)
    curve.append((float(c["rate"]), round(100.0 * (B - tv) / B, 4), c["config"]))
curve.sort(); log("curve: " + ", ".join("%.4f->%.3f" % (r, f) for r, f, _ in curve))
(OUT / "selection" / f"curve_{fam}.csv").write_text("rate,reduction_visible_pct,config\n" + "\n".join("%.4f,%.4f,%s" % x for x in curve) + "\n")
matched_rows = [r for r in csv.DictReader((OUT / "selection/matched_rates_tmeb_bench95.csv").open()) if r["model"] == fam]
budgets = [int(x) for x in a.budgets.split(",")]; matched_rows = [r for r in matched_rows if int(r["budget"]) in budgets]; assert matched_rows
def blab(r): return "b%02d_beta%s" % (int(r["budget"]), r["beta"].replace(".", ""))
if a.dry: log("dry: targets " + ", ".join("%s:%s" % (blab(r), r["meas_T"]) for r in matched_rows)); sys.exit(0)
assert curve, "run the fixed phase first"
f_at_1 = next((f for r, f, _ in curve if abs(r - 1.0) < 1e-9), None)
TRI = (OUT / "compression" / f"trials_{fam}.jsonl").open("a", encoding="utf-8"); LOGF = (OUT / "compression" / f"compression_log_{fam}.jsonl").open("a", encoding="utf-8")
chosen_rows = []; cfg_rows = []; memo = {}
for m in matched_rows:
    bb = int(m["budget"]); T = float(m["meas_T"]); cfgname = "lcz_%s_%s" % (fam, blab(m))
    meta = dict(model=fam, budget_pp=bb, tmeb_set=m["set"], tmeb_measured_reduction=T, tmeb_beta=m["beta"])
    log("=== %s target T*=%.4f (TMEB set %s, beta %s)" % (cfgname, T, m["set"], m["beta"]))
    key = round(T, 4)
    if key in memo:
        rate, red, recs, trials_n, unreachable, src = memo[key]; log("  same target as an earlier budget: reusing rate %.4f (reduction %.4f)" % (rate, red))
    else:
        trials = []
        def run_trial(rate):
            rate = round(rate, 4)
            for r_, f_, rec_ in trials:
                if abs(r_ - rate) < 5e-5: return r_, f_, rec_
            tdir = OUT / "datasets_trials" / ("%s_%s" % (fam, blab(m))) / ("r%.4f" % rate)
            if tdir.exists(): shutil.rmtree(tdir)
            t2 = time.time(); tv, recs = compress_all(rate, cfgname, tdir, "calibrated", meta, cnt); red = round(100.0 * (B - tv) / B, 4)
            trials.append((rate, red, recs))
            TRI.write(json.dumps(dict(family=fam, budget_pp=bb, beta=m["beta"], target=T, trial=len(trials), rate=rate, reduction_visible_pct=red, diff=round(red - T, 4), seconds=round(time.time() - t2, 1), dir=str(tdir))) + "\n"); TRI.flush()
            log("  trial %d rate=%.4f -> reduction %.4f (target %.4f, diff %+.4f) %.0fs" % (len(trials), rate, red, T, red - T, time.time() - t2))
            return rate, red, recs
        unreachable = False
        if f_at_1 is not None and T <= max(f_at_1, 0.0) + a.tol + 1e-9:
            unreachable = True; run_trial(1.0); log("  target within tol of the rate-1.0 reduction (%.3f): rate 1.0 used, flagged" % f_at_1)
        else:
            pts = [(r, f) for r, f, _ in curve]
            lo = max([(r, f) for r, f in pts if f >= T], key=lambda x: x[0], default=None); hi = min([(r, f) for r, f in pts if f <= T], key=lambda x: x[0], default=None)
            if lo is None: lo = (0.02, None)
            if hi is None: hi = (1.0, f_at_1)
            def interp(lo, hi):
                (r1, f1), (r2, f2) = lo, hi
                if f1 is None or f2 is None or f1 == f2: return (r1 + r2) / 2
                return r1 + (r2 - r1) * (f1 - T) / (f1 - f2)
            while True:
                guess = min(max(interp(lo, hi), lo[0] + 1e-4), hi[0] - 1e-4) if hi[0] - lo[0] > 2e-4 else (lo[0] + hi[0]) / 2
                rate, red, _ = run_trial(guess)
                if abs(red - T) <= a.tol or len(trials) >= a.max_trials: break
                if red > T: lo = (rate, red)
                else: hi = (rate, red)
                if hi[0] - lo[0] < 1e-4: break
        rate, red, recs = min(trials, key=lambda x: abs(x[1] - T)); trials_n = len(trials)
        src = OUT / "datasets_trials" / ("%s_%s" % (fam, blab(m))) / ("r%.4f" % rate); memo[key] = (rate, red, recs, trials_n, unreachable, src)
    dst = OUT / "datasets" / cfgname
    if dst.exists(): shutil.rmtree(dst)
    shutil.copytree(src, dst)
    for rec in recs:
        rec = dict(rec); rec.update(config=cfgname, matched_budget_pp=bb, tmeb_set=m["set"], tmeb_measured_reduction=T, tmeb_beta=m["beta"],
                                   visible_code_path=str(dst / rec["task_id"] / VISIBLE_FILENAME), prompt_path=str(dst / rec["task_id"] / PROMPT_FILENAME),
                                   calibration_target_reduction=T, calibration_achieved_reduction=red, calibration_trials=trials_n, calibration_unreachable=unreachable)
        assert sha((dst / rec["task_id"] / VISIBLE_FILENAME).read_text(encoding="utf-8")) == rec["compressed_visible_code_sha256"]
        LOGF.write(json.dumps(rec) + "\n")
    LOGF.flush(); os.fsync(LOGF.fileno())
    cfg_rows.append(dict(config=cfgname, kind="calibrated", rate=rate, model=fam, budget_pp=bb, tmeb_set=m["set"], tmeb_measured_reduction=T, tmeb_beta=m["beta"]))
    chosen_rows.append(dict(model=fam, budget=bb, beta=m["beta"], set=m["set"], pred_T=m["pred_T"], meas_T=T, emp_err=m["emp_err"], calibrated_rate=rate,
                            achieved_reduction_visible_pct=red, diff_pp=round(red - T, 4), trials=trials_n, unreachable=unreachable, counter=MECH))
    log("  CHOSEN %s rate=%.4f reduction=%.4f diff=%+.4f trials=%d%s" % (cfgname, rate, red, red - T, trials_n, " UNREACHABLE" if unreachable else ""))
with (OUT / "compression" / f"configurations_{fam}.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(cfg_rows[0].keys())); w.writeheader(); w.writerows(cfg_rows)
with (OUT / "selection" / f"calibrated_rates_{fam}.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(chosen_rows[0].keys())); w.writeheader(); w.writerows(chosen_rows)
log("CALIB DONE %s configs=%d" % (fam, len(cfg_rows)))
