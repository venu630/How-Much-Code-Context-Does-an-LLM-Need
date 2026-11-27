#!/usr/bin/env python3
"""
benchmark_1212 step 4c: build the frozen input set of each task from its accepted strategy.
Sources: strategies/<pid>/strategy.py (EXAMPLES + inputs()), seeds/codenet_io/<pid>/input.txt.
Draw in batches (BATCH) with Hypothesis seed = batch index; run the original with mask tracing; keep inputs that run
cleanly (exit ok, <= RUN_TIMEOUT s) and execute the masked lines; de-duplicate by input text; stop at TARGET kept or
MAX_DRAWN drawn. Expected output = normalised stdout of the original (same normalisation as the kit).
Outputs: inputs/<pid>/inputs.jsonl, inputs/<pid>/summary.json
Usage: python gen_inputs_1212.py [--pids ...] [--target 200] [--max-drawn 10000] [--workers 32]
"""
import argparse, concurrent.futures as cf, hashlib, importlib.util, json, os, subprocess, sys, time
from pathlib import Path
ROOT = Path("<SERVER_ROOT>/benchmark_1212_v1")
PROG_PY = os.environ.get("PROG_PYTHON", "<SERVER_ROOT>/benchmark_1212_v1/venv_prog/bin/python")  # interpreter for every program execution (numpy/scipy/numba available)
PROG_ENV = {**os.environ, "PYTHONHASHSEED": "0", "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1", "NUMBA_NUM_THREADS": "1"}  # deterministic str hashing for set/dict iteration order
HERE = Path(__file__).resolve().parent; RUN_TRACED = HERE / "run_traced.py"
BATCH, RUN_TIMEOUT, MAX_INPUT_CHARS = 500, 10, 200000

def normalize_output(text):   # identical to 52a_extract_gpt54mini_final454.normalize_output
    if text is None: return ""
    return "\n".join(line.rstrip() for line in str(text).strip().splitlines()).strip()

def load_module(path):
    spec = importlib.util.spec_from_file_location("strategy_mod_" + hashlib.md5(str(path).encode()).hexdigest(), path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def draw(strategy, n, seed):
    from hypothesis import given, settings, HealthCheck, Phase, seed as hseed
    out = []
    @hseed(seed)
    @settings(max_examples=n, database=None, deadline=None, phases=[Phase.generate], suppress_health_check=list(HealthCheck))
    @given(strategy)
    def collect(x): out.append(x)
    collect(); return out

def run_traced(original, start, end, stdin_text):
    t0 = time.time()
    try:
        p = subprocess.run([PROG_PY, str(RUN_TRACED), str(original), str(start), str(end)], input=stdin_text, text=True,
                           capture_output=True, timeout=RUN_TIMEOUT, cwd=str(original.parent), env=PROG_ENV)
    except subprocess.TimeoutExpired:
        return {"status": "timeout", "seconds": round(time.time() - t0, 2)}
    lines = p.stderr.rstrip().splitlines(); tr = next((l for l in reversed(lines) if l.startswith("@@TRACE ")), None)
    rec = {"status": "ok", "seconds": round(time.time() - t0, 2), "stdout": p.stdout}
    if tr is None: rec["status"] = "error:trace_missing"; return rec
    rec.update(json.loads(tr[8:]))
    if rec["exit"] not in ("ok", "systemexit"): rec["status"] = "error:" + rec["exit"]
    return rec

def process_task(meta, target, max_drawn, workers):
    pid, tid = meta["problem_id"], meta["task_id"]; sdir = ROOT / "strategies" / pid; odir = ROOT / "inputs" / pid
    odir.mkdir(parents=True, exist_ok=True)
    rec = json.loads((sdir / "record.json").read_text()) if (sdir / "record.json").exists() else {}
    summ = {"problem_id": pid, "task_id": tid, "strategy_status": rec.get("final_status"), "mask_reachable_in_validation": rec.get("mask_reachable")}
    if rec.get("final_status") != "accepted":
        summ.update({"status": "no_accepted_strategy", "kept": 0}); (odir / "summary.json").write_text(json.dumps(summ, indent=1)); return summ
    original = ROOT / "tasks" / tid / "original.py"; start, end = meta["start_line"], meta["end_line"]
    m = load_module(sdir / "strategy.py"); strat = m.inputs()
    seeds = [("example", e) for e in m.EXAMPLES]
    sp = ROOT / "seeds" / "codenet_io" / pid / "input.txt"
    if sp.exists(): seeds.append(("codenet", sp.read_text(encoding="utf-8", errors="replace")))
    kept, seen, stats = [], set(), {"drawn": 0, "seeds": len(seeds), "run": 0, "clean": 0, "mask_hit": 0, "timeout": 0, "error": 0, "duplicate": 0, "too_long": 0}
    t0 = time.time(); batch = 0
    def consider(items):
        todo = []
        for origin, s in items:
            if len(s) > MAX_INPUT_CHARS: stats["too_long"] += 1; continue
            h = hashlib.sha256(s.encode()).hexdigest()
            if h in seen: stats["duplicate"] += 1; continue
            seen.add(h); todo.append((origin, s, h))
        with cf.ThreadPoolExecutor(max_workers=workers) as ex:
            res = list(ex.map(lambda t: (t, run_traced(original, start, end, t[1])), todo))
        for (origin, s, h), r in res:
            stats["run"] += 1
            if r["status"] == "timeout": stats["timeout"] += 1; continue
            if r["status"] != "ok": stats["error"] += 1; continue
            stats["clean"] += 1
            if not r["mask_hit"]: continue
            stats["mask_hit"] += 1
            kept.append({"input_id": len(kept), "origin": origin, "batch": batch, "input": s, "input_sha256": h,
                         "expected_output": normalize_output(r["stdout"]), "mask_lines_hit": r["mask_lines_hit"], "seconds_traced": r["seconds"]})
    consider(seeds)
    while len(kept) < target and stats["drawn"] < max_drawn:
        batch += 1
        try:
            items = draw(strat, BATCH, batch)
        except Exception as e:  # a strategy may raise for some seeds (e.g. empty pool -> invalid interval); skip the batch
            stats["draw_errors"] = stats.get("draw_errors", 0) + 1; stats["last_draw_error"] = f"{type(e).__name__}: {str(e)[:200]}"
            if stats["draw_errors"] >= 20: break
            continue
        stats["drawn"] += len(items); consider([("drawn", s) for s in items])
    kept = kept[:target]
    with (odir / "inputs.jsonl").open("w", encoding="utf-8") as f:
        for k in kept: f.write(json.dumps(k, ensure_ascii=False) + "\n")
    summ.update({"status": "ok" if kept else "no_covering_input", "kept": len(kept), "distinct_outputs": len({k["expected_output"] for k in kept}),
                 "kept_by_origin": {o: sum(1 for k in kept if k["origin"] == o) for o in ("example", "codenet", "drawn")},
                 "batches": batch, **stats, "clean_rate": round(stats["clean"] / max(1, stats["run"]), 3),
                 "mask_hit_rate_of_clean": round(stats["mask_hit"] / max(1, stats["clean"]), 3), "seconds": round(time.time() - t0, 1)})
    (odir / "summary.json").write_text(json.dumps(summ, indent=1)); return summ

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--pids", default=""); ap.add_argument("--target", type=int, default=200)
    ap.add_argument("--max-drawn", type=int, default=10000); ap.add_argument("--workers", type=int, default=32); ap.add_argument("--force", action="store_true"); ap.add_argument("--shard", default="", help="k/n: process metas with index %% n == k")
    a = ap.parse_args()
    metas = [json.loads(l) for l in (ROOT / "manifest.jsonl").open(encoding="utf-8")]
    if a.pids: want = set(a.pids.split(",")); metas = [m for m in metas if m["problem_id"] in want]
    if a.shard:
        k, n = map(int, a.shard.split("/")); metas = [m for i, m in enumerate(metas) if i % n == k]
    for m in metas:
        sp = ROOT / "inputs" / m["problem_id"] / "summary.json"
        if sp.exists() and not a.force: print(f"[skip] {m['problem_id']}"); continue
        try:
            s = process_task(m, a.target, a.max_drawn, a.workers)
        except Exception as e:
            s = {"problem_id": m["problem_id"], "task_id": m["task_id"], "status": "crash", "kept": 0, "error": f"{type(e).__name__}: {str(e)[:300]}"}
            (ROOT / "inputs" / m["problem_id"]).mkdir(parents=True, exist_ok=True); (ROOT / "inputs" / m["problem_id"] / "summary.json").write_text(json.dumps(s, indent=1))
        print(f"[{s['status']}] {m['problem_id']} kept={s.get('kept')} drawn={s.get('drawn')} clean_rate={s.get('clean_rate')} "
              f"hit_rate={s.get('mask_hit_rate_of_clean')} distinct_out={s.get('distinct_outputs')} {s.get('seconds')}s", flush=True)

if __name__ == "__main__":
    main()
