#!/usr/bin/env python3
"""W7 refinements on the 526 dead-region programs (reads results/dead_regions.csv and cov/<pid>/):
 - numba: is the mask inside a function decorated with numba jit/njit? If so, rerun the saved inputs with NUMBA_DISABLE_JIT=1
   under the full-line tracer and report whether the mask then executes (tracer blind spot, not dead code).
 - shadowed: is the enclosing dead function redefined later in the same scope (same name), so the first definition is dead?
 - template copies: AST-identical copies of the enclosing dead function across excluded programs (reused personal libraries).
 - broken reference: programs where no run finished cleanly (n_ok == 0) or the generator says the reference crashes.
Writes results/refinements.json and results/refinements.csv."""
import ast, csv, json, collections, subprocess, sys, os
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import classify_dead_regions as cd

rows = list(csv.DictReader((cd.ROOT / "results" / "dead_regions.csv").open()))
metas = {json.loads(l)["problem_id"]: json.loads(l) for l in (cd.B / "manifest.jsonl").open(encoding="utf-8")}

def enclosing_functions(tree, mask):
    pm = cd.parent_map(tree); chain = []; n = mask
    while n in pm:
        n = pm[n]
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)): chain.append(n)
    return chain, pm  # innermost first

def deco_names(f):
    out = []
    for d in f.decorator_list:
        out.append(ast.unparse(d))
    return out

out = []
dumps = collections.Counter(); dump_of = {}
for r in rows:
    pid = r["problem_id"]; m = metas[pid]
    src = (cd.B / "tasks" / m["task_id"] / "original.py").read_text(errors="replace"); tree = ast.parse(src)
    mask, _ = cd.find_mask_node(tree, m["start_line"], m["end_line"], m["node_type"])
    funcs, pm = enclosing_functions(tree, mask)
    decos = [d for f in funcs for d in deco_names(f)]
    numba = any(("jit" in d.lower()) or ("numba" in d.lower()) for d in decos) or any(("jit" in d.lower()) for d in decos)
    rec = {"problem_id": pid, "cause": r["cause"], "sub": r["sub"], "numba_decorated": numba, "decorators": ";".join(decos)[:120],
           "mask_hit_nojit": None, "shadowed": False, "owner": r["detail"].split(" (")[0] if "never called" in r["cause"] else "",
           "n_ok": int(r["n_ok"]), "gen_says_crash": any(k in r["gen_note"].lower() for k in ("crashes on every", "fails on every", "does not solve", "does not read this problem")),
           "gen_says_numba": ("numba" in r["gen_note"].lower()) or ("njit" in r["gen_note"].lower())}
    # the dead function that the classifier blamed = outermost never-entered function: with the "function never called" cause
    # it is the outermost function in the chain whose body is not covered. Use coverage to find it.
    cov = set(json.load((cd.ROOT / "cov" / pid / "coverage.json").open())["covered_lines"])
    dead_f = None
    for f in reversed(funcs):  # outermost first
        if not cd.block_entered(f.body, cov):
            dead_f = f; break
    if dead_f is not None:
        parent = pm[dead_f]
        _, block = cd.container_field(parent, dead_f)
        later = [s for s in (block or []) if isinstance(s, (ast.FunctionDef, ast.AsyncFunctionDef)) and s.name == dead_f.name and s.lineno > dead_f.lineno]
        rec["shadowed"] = bool(later)
        if not numba:
            d = ast.dump(dead_f, include_attributes=False); dump_of[pid] = d; dumps[d] += 1
        rec["dead_func_name"] = dead_f.name; rec["dead_func_lines"] = dead_f.end_lineno - dead_f.lineno + 1
    if numba:
        inputs = json.load((cd.ROOT / "cov" / pid / "inputs.json").open())
        texts = [t for t in ([ (cd.B / "seeds" / "codenet_io" / pid / "input.txt").read_text(errors="replace")] if (cd.B / "seeds" / "codenet_io" / pid / "input.txt").exists() else []) + inputs.get("examples", []) + inputs.get("drawn", [])[:10]]
        hit = False; exits = []
        env_save = dict(cd.PROG_ENV); cd.PROG_ENV["NUMBA_DISABLE_JIT"] = "1"
        try:
            for t in texts:
                res = cd.run_cov(cd.B / "tasks" / m["task_id"] / "original.py", t); exits.append(res["exit"])
                if any(m["start_line"] <= l <= m["end_line"] for l in res["lines"]): hit = True; break
        finally:
            cd.PROG_ENV.clear(); cd.PROG_ENV.update(env_save)
        rec["mask_hit_nojit"] = hit; rec["nojit_exits"] = ";".join(sorted(set(exits)))
    out.append(rec)
for rec in out:
    d = dump_of.get(rec["problem_id"]); rec["template_copies"] = dumps[d] if d else 0
summ = {"n": len(out), "numba_decorated": sum(r["numba_decorated"] for r in out), "numba_mask_hit_nojit": sum(1 for r in out if r["mask_hit_nojit"]),
        "numba_pids": [(r["problem_id"], r["mask_hit_nojit"], r.get("nojit_exits")) for r in out if r["numba_decorated"]],
        "gen_says_numba": sum(r["gen_says_numba"] for r in out), "shadowed": sum(r["shadowed"] for r in out),
        "shadowed_pids": [r["problem_id"] for r in out if r["shadowed"]], "n_ok_zero": sum(r["n_ok"] == 0 for r in out),
        "gen_says_crash": sum(r["gen_says_crash"] for r in out), "gen_says_crash_pids": [r["problem_id"] for r in out if r["gen_says_crash"]],
        "dead_funcs": sum(1 for r in out if r.get("dead_func_name") and not r["numba_decorated"]),
        "template_copies_ge2": sum(1 for r in out if r["template_copies"] >= 2), "template_copies_ge5": sum(1 for r in out if r["template_copies"] >= 5),
        "distinct_dead_func_asts": len(dumps), "top_copies": [(next(r["dead_func_name"] for r in out if dump_of.get(r["problem_id"]) == d), c) for d, c in dumps.most_common(15)],
        "owner_counts": collections.Counter(r["owner"] for r in out if r["owner"]).most_common(30),
        "dead_func_lines_median": sorted(r["dead_func_lines"] for r in out if r.get("dead_func_lines"))[len([r for r in out if r.get("dead_func_lines")]) // 2]}
(cd.ROOT / "results" / "refinements.json").write_text(json.dumps(summ, indent=1))
with (cd.ROOT / "results" / "refinements.csv").open("w", newline="") as fh:
    cols = ["problem_id", "cause", "sub", "owner", "dead_func_name", "dead_func_lines", "template_copies", "shadowed", "numba_decorated", "decorators", "mask_hit_nojit", "nojit_exits", "n_ok", "gen_says_crash", "gen_says_numba"]
    w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(out)
print(json.dumps(summ, indent=1)); print("REFINE DONE")
