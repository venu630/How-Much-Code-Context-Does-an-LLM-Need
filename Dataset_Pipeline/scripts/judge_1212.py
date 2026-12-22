#!/usr/bin/env python3
"""
benchmark_1212 step 7: judge model completions by differential testing against the original on the frozen input set.
Extraction, splicing and syntax check reuse the kit's unified extractor (58a_extract_unified_final454.py: make_variants,
replace_mask_line, syntax_check, run_solution, normalize_output) exactly as evaluate_kit.process_one does; only the
oracle changes: every kept input must give the original's normalised output (8 s per run). Best variant = most agreeing
inputs (ties as in the kit). Verdict correct iff all inputs agree.
Outputs: judge/<fam>/<tid>/{solution_<variant>.py, result.json}, results/judge_<fam>.jsonl
Usage: python judge_1212.py --family qwen [--pids ...] [--workers 16] [--run-timeout 8]
"""
import argparse, concurrent.futures as cf, importlib.util, json, sys, time
import subprocess
import os
from pathlib import Path
C = Path("<SERVER_ROOT>"); ROOT = C / "benchmark_1212_v1"
KIT = C / "common_solved_kit_final91" / "scripts"
spec = importlib.util.spec_from_file_location("extractor_unified", KIT / "58a_extract_unified_final454.py")
extractor = importlib.util.module_from_spec(spec); spec.loader.exec_module(extractor)
PROG_PY = os.environ.get("PROG_PYTHON", str(ROOT / "venv_prog" / "bin" / "python"))  # same interpreter as inputs/mutation stages
PROG_ENV = {**os.environ, "PYTHONHASHSEED": "0", "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1", "NUMBA_NUM_THREADS": "1"}
def _run_solution(solution_path, stdin_text, timeout_seconds):
    """Kit run_solution semantics, but with the benchmark's program interpreter and a fixed hash seed."""
    try:
        r = subprocess.run([PROG_PY, str(solution_path)], input=stdin_text, text=True, capture_output=True, timeout=timeout_seconds,
                           cwd=str(solution_path.parent), env=PROG_ENV)
    except subprocess.TimeoutExpired:
        return None, "timeout"
    except Exception as e:
        return None, f"run_error:{type(e).__name__}:{e}"
    if r.returncode != 0:
        return r.stdout, f"nonzero_return:{r.returncode}:{r.stderr[-500:]}"
    return r.stdout, ""
extractor.run_solution = _run_solution

def judge_task(fam, meta, inputs, run_timeout, workers):
    tid, pid = meta["task_id"], meta["problem_id"]; gdir = ROOT / "generation" / fam / tid; jdir = ROOT / "judge" / fam / tid
    jdir.mkdir(parents=True, exist_ok=True)
    base = {"task_id": tid, "problem_id": pid, "node_type": meta["node_type"], "mask_position_bin": meta["mask_position_bin"], "model_family": fam,
            "n_inputs": len(inputs)}
    raw_path = gdir / "raw_completion.txt"
    if not raw_path.exists():
        res = {**base, "status": "missing_raw_completion", "correct": False}; (jdir / "result.json").write_text(json.dumps(res, indent=1)); return res
    raw = extractor.safe_read(raw_path); masked = extractor.safe_read(ROOT / "tasks" / tid / "masked.py")
    variants = extractor.make_variants(raw, masked); vres = []
    for name, fragment in variants:
        code = extractor.replace_mask_line(masked, fragment); sol = jdir / f"solution_{name}.py"; sol.write_text(code, encoding="utf-8")
        ok, err = extractor.syntax_check(code)
        if not ok:
            vres.append({"variant": name, "syntax_ok": False, "syntax_error": err, "agree": 0, "agreement": []}); continue
        def one(inp):
            out, e = extractor.run_solution(sol, inp["input"], run_timeout)
            got = extractor.normalize_output(out if out is not None else "")
            return (not e) and got == inp["expected_output"], (e or ("" if got == inp["expected_output"] else "output_differs"))
        with cf.ThreadPoolExecutor(max_workers=workers) as ex: r = list(ex.map(one, inputs))
        # timeouts under parallel load are unreliable: re-run every timed-out input serially (as run_post_generation did)
        rechecked = 0; consecutive = 0
        for i, (a, e) in enumerate(r):
            if e == "timeout":
                if consecutive >= 3:      # three serial re-checks in a row still timed out: the program is genuinely slow, keep the rest
                    continue
                r[i] = one(inputs[i]); rechecked += 1
                consecutive = consecutive + 1 if r[i][1] == "timeout" else 0
        agreement = [bool(a) for a, _ in r]; first_fail = next((i for i, a in enumerate(agreement) if not a), None)
        vres.append({"variant": name, "syntax_ok": True, "syntax_error": "", "agree": sum(agreement), "agreement": agreement, "timeouts_rechecked": rechecked,
                     "timeouts_final": sum(1 for _, e in r if e == "timeout"),
                     "first_disagreeing_input": first_fail, "first_disagreement_reason": (r[first_fail][1] if first_fail is not None else None)})
    if not vres:
        best = {"variant": "no_variant", "syntax_ok": False, "syntax_error": "no usable code extracted", "agree": 0, "agreement": []}
    else:
        best = sorted(vres, key=lambda x: (x["agree"], 1 if x["syntax_ok"] else 0, -len(x.get("syntax_error", ""))), reverse=True)[0]
    res = {**base, "status": "judged", "num_variants": len(vres), "best_variant": best["variant"], "syntax_ok": best["syntax_ok"],
           "timeouts_rechecked": best.get("timeouts_rechecked", 0), "timeouts_final": best.get("timeouts_final", 0),
           "syntax_error": best["syntax_error"], "agree": best["agree"], "correct": best["agree"] == len(inputs) and len(inputs) > 0,
           "first_disagreeing_input": best.get("first_disagreeing_input"), "first_disagreement_reason": best.get("first_disagreement_reason"),
           "agreement_vector": best["agreement"],
           "verdict_at_k": {str(k): (all(best["agreement"][:k]) if best["syntax_ok"] and len(inputs) >= k else (False if not best["syntax_ok"] else None))
                            for k in (5, 10, 20, 50, 100, 200)},
           "variants": [{k: v for k, v in x.items() if k != "agreement"} for x in vres]}
    (jdir / "result.json").write_text(json.dumps(res, indent=1)); return res

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--family", required=True); ap.add_argument("--pids", default="")
    ap.add_argument("--workers", type=int, default=16); ap.add_argument("--run-timeout", type=int, default=8); ap.add_argument("--force", action="store_true"); ap.add_argument("--shard", default="", help="k/n: process metas with index %% n == k")
    a = ap.parse_args(); fam = a.family
    metas = [json.loads(l) for l in (ROOT / "manifest.jsonl").open(encoding="utf-8")]
    if a.pids: want = set(a.pids.split(",")); metas = [m for m in metas if m["problem_id"] in want]
    if a.shard:
        k, n = map(int, a.shard.split("/")); metas = [m for i, m in enumerate(metas) if i % n == k]
    (ROOT / "results").mkdir(exist_ok=True); out = (ROOT / "results" / (f"judge_{fam}.jsonl" if not a.shard else f"judge_{fam}_shard{a.shard.replace('/', 'of')}.jsonl"))
    done = {}
    if out.exists():
        for l in out.open(): r = json.loads(l); done[r["task_id"]] = r
    t0 = time.time(); n = c = 0
    for m in metas:
        idir = ROOT / "inputs" / m["problem_id"]
        if not (idir / "inputs.jsonl").exists(): continue
        inputs = [json.loads(l) for l in (idir / "inputs.jsonl").open(encoding="utf-8")]
        if not inputs: continue
        if m["task_id"] in done and not a.force: r = done[m["task_id"]]
        else: r = judge_task(fam, m, inputs, a.run_timeout, a.workers); done[m["task_id"]] = r
        n += 1; c += bool(r.get("correct"))
        print(f"[{'correct' if r.get('correct') else 'wrong'}] {fam} {m['task_id']} {m['problem_id']} agree={r.get('agree')}/{r['n_inputs']} "
              f"variant={r.get('best_variant')} reason={r.get('first_disagreement_reason')}", flush=True)
    with out.open("w", encoding="utf-8") as f:
        for tid in sorted(done): f.write(json.dumps(done[tid], ensure_ascii=False) + "\n")
    print(f"[done] {fam} judged {n} correct {c} in {round(time.time()-t0)}s", flush=True)

if __name__ == "__main__":
    main()
