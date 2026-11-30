#!/usr/bin/env python3
"""W7: how common is dead code in the benchmark programs themselves? For each of the 588 benchmark programs, collect inputs the
same way as for the excluded programs (sample + generator examples + 25 draws), trace line coverage, and count functions/methods
whose body never executes and the fraction of statement lines never executed. The same statistics are computed for the 526 from
their saved coverage. Writes results/dead_code_prevalence.{csv,json}."""
import ast, csv, json, collections, sys, statistics
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import classify_dead_regions as cd

metas = {json.loads(l)["problem_id"]: json.loads(l) for l in (cd.B / "manifest.jsonl").open(encoding="utf-8")}
group = {}
for p in metas:
    s = json.loads((cd.B / "inputs" / p / "summary.json").read_text())
    group[p] = "bench588" if (s.get("status") == "ok" and s.get("kept") == 200) else ("dead526" if s.get("status") == "no_covering_input" else "other")

def stats(pid, cov):
    m = metas[pid]; src = (cd.B / "tasks" / m["task_id"] / "original.py").read_text(errors="replace"); tree = ast.parse(src)
    funcs = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    dead_funcs = [f for f in funcs if not cd.block_entered(f.body, cov)]
    sl = cd.stmt_lines(tree)
    return {"problem_id": pid, "group": group[pid], "n_funcs": len(funcs), "n_dead_funcs": len(dead_funcs),
            "dead_func_lines": sum(f.end_lineno - f.lineno + 1 for f in dead_funcs), "stmt_lines": len(sl),
            "dead_fraction": round(1 - len(sl & cov) / len(sl), 3) if sl else None, "mask_hit": any(m["start_line"] <= l <= m["end_line"] for l in cov)}

def one(pid):
    cj = cd.ROOT / "cov" / pid / "coverage.json"
    if cj.exists():
        cov = set(json.load(cj.open())["covered_lines"]); n_in = json.load(cj.open())["n_inputs"]
    else:
        inputs, _ = cd.draw_inputs(pid, 25); cov = set(); exits = []
        for k, s in inputs:
            r = cd.run_cov(cd.B / "tasks" / metas[pid]["task_id"] / "original.py", s); cov |= r["lines"]; exits.append(r["exit"])
        n_in = len(inputs)
        (cd.ROOT / "cov" / pid).mkdir(parents=True, exist_ok=True)
        cj.write_text(json.dumps({"covered_lines": sorted(cov), "exits": exits, "n_inputs": n_in}))
    st = stats(pid, cov); st["n_inputs"] = n_in; return st

pids = [p for p in sorted(metas) if group[p] in ("bench588", "dead526")]
rows = []
with ThreadPoolExecutor(32) as ex:
    for k, st in enumerate(ex.map(one, pids), 1):
        rows.append(st)
        if k % 100 == 0: cd.log(f"{k}/{len(pids)}")
with (cd.ROOT / "results" / "dead_code_prevalence.csv").open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
summ = {}
for g in ("bench588", "dead526"):
    rs = [r for r in rows if r["group"] == g]
    df = [r["dead_fraction"] for r in rs if r["dead_fraction"] is not None]
    summ[g] = {"n": len(rs), "mask_hit": sum(r["mask_hit"] for r in rs), "with_dead_function": sum(r["n_dead_funcs"] > 0 for r in rs),
               "with_ge3_dead_functions": sum(r["n_dead_funcs"] >= 3 for r in rs), "dead_funcs_median": statistics.median(r["n_dead_funcs"] for r in rs),
               "funcs_median": statistics.median(r["n_funcs"] for r in rs), "dead_fraction_median": statistics.median(df), "dead_fraction_q1": sorted(df)[len(df)//4],
               "dead_fraction_q3": sorted(df)[3*len(df)//4], "dead_fraction_ge_half": sum(x >= 0.5 for x in df), "inputs_mean": round(statistics.mean(r["n_inputs"] for r in rs), 1)}
(cd.ROOT / "results" / "dead_code_prevalence.json").write_text(json.dumps(summ, indent=1))
print(json.dumps(summ, indent=1)); print("PREVALENCE DONE")
