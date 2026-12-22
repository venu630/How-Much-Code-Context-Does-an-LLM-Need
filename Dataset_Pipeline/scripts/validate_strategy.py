#!/usr/bin/env python3
"""
Validate one Hypothesis input strategy module against the original program.
Usage: python validate_strategy.py <strategy.py> <original.py> <start_line> <end_line> <n_draw> <seed> <out.json>
Draws n_draw inputs (plus EXAMPLES), runs the original with mask tracing, and writes a JSON summary.
"""
import importlib.util, json, os, subprocess, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
RUN_TRACED = HERE / "run_traced.py"
RUN_TIMEOUT = 10
PROG_PY = os.environ.get("PROG_PYTHON", "<SERVER_ROOT>/benchmark_1212_v1/venv_prog/bin/python")  # interpreter for every program execution (numpy/scipy/numba available)
PROG_ENV = {**os.environ, "PYTHONHASHSEED": "0", "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1", "NUMBA_NUM_THREADS": "1"}  # deterministic str hashing for set/dict iteration order
MAX_INPUT_CHARS = 200000

def load_module(path):
    spec = importlib.util.spec_from_file_location("strategy_mod", path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def draw(strategy, n, seed):
    from hypothesis import given, settings, HealthCheck, Phase, seed as hseed
    out = []
    @hseed(seed)
    @settings(max_examples=n, database=None, deadline=None, phases=[Phase.generate],
              suppress_health_check=list(HealthCheck), derandomize=False)
    @given(strategy)
    def collect(x): out.append(x)
    collect()
    return out

def run_one(original, start, end, stdin_text):
    t0 = time.time()
    try:
        p = subprocess.run([PROG_PY, str(RUN_TRACED), str(original), str(start), str(end)], input=stdin_text,
                           text=True, capture_output=True, timeout=RUN_TIMEOUT, cwd=str(Path(original).parent), env=PROG_ENV)
    except subprocess.TimeoutExpired:
        return {"status": "timeout", "seconds": round(time.time()-t0, 2)}
    return parse_run(p.stdout, p.stderr, t0)

def parse_run(stdout, stderr, t0):
    rec = {"status": "ok", "seconds": round(time.time()-t0, 2), "stdout": stdout}
    lines = stderr.rstrip().splitlines()
    tr_line = next((l for l in reversed(lines) if l.startswith("@@TRACE ")), None)
    prog_err = "\n".join(l for l in lines if not l.startswith("@@TRACE "))
    rec["stderr_tail"] = prog_err[-400:]
    if tr_line is None:
        rec["mask_hit"] = None; rec["exit"] = "trace_missing"
    else:
        try: rec.update(json.loads(tr_line[len("@@TRACE "):]))
        except Exception: rec["mask_hit"] = None; rec["exit"] = "trace_unparsable"
    if rec.get("exit") not in ("ok", "systemexit"):
        rec["status"] = "error:" + str(rec.get("exit"))
    return rec

def main():
    spath, original, start, end, n_draw, seed, out = sys.argv[1:8]
    start, end, n_draw, seed = int(start), int(end), int(n_draw), int(seed)
    res = {"strategy": spath, "import_ok": False}
    try:
        m = load_module(spath)
        ex = getattr(m, "EXAMPLES", None)
        assert isinstance(ex, list) and ex and all(isinstance(e, str) for e in ex), "EXAMPLES must be a non-empty list of str"
        strat = m.inputs()
        drawn = draw(strat, n_draw, seed)
        assert all(isinstance(d, str) for d in drawn), "inputs() must generate str"
        res["import_ok"] = True
    except BaseException as e:  # noqa
        res["error"] = f"{type(e).__name__}: {str(e)[:800]}"
        Path(out).write_text(json.dumps(res, indent=1)); print(json.dumps(res)); return
    inputs = [("example", e) for e in ex] + [("drawn", d) for d in drawn]
    details = []; failing = []
    for kind, s in inputs:
        if len(s) > MAX_INPUT_CHARS:
            rec = {"status": "error:too_long"}
        else:
            rec = run_one(original, start, end, s)
        details.append({"kind": kind, "chars": len(s), "status": rec["status"], "mask_hit": rec.get("mask_hit"),
                        "seconds": rec.get("seconds")})
        if rec["status"] != "ok" and len(failing) < 4:
            failing.append({"kind": kind, "input_head": s[:300], "status": rec["status"], "stderr_tail": rec.get("stderr_tail", "")[-300:]})
    n = len(details); clean = sum(1 for d in details if d["status"] == "ok")
    hit = sum(1 for d in details if d["status"] == "ok" and d["mask_hit"])
    distinct = len(set(s for _, s in inputs))
    res.update({"n_inputs": n, "n_examples": len(ex), "n_drawn": len(drawn), "clean": clean, "clean_rate": round(clean/n, 3),
                "mask_hit": hit, "mask_hit_rate_of_clean": round(hit/max(1, clean), 3), "distinct_inputs": distinct,
                "distinct_rate": round(distinct/n, 3), "timeouts": sum(1 for d in details if d["status"] == "timeout"),
                "failing_examples": failing, "details": details})
    Path(out).write_text(json.dumps(res, indent=1)); print(json.dumps({k: v for k, v in res.items() if k not in ("details", "failing_examples")}))

if __name__ == "__main__":
    main()
