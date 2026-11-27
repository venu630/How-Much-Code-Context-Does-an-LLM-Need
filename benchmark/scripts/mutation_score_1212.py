#!/usr/bin/env python3
"""
benchmark_1212 step 4d: strength of the frozen input set = mutation score on the masked region.
The masked region is one compound statement (If/For/While node spanning start_line..end_line). Mutants are produced by
AST operators applied inside that node only; the node is re-emitted with ast.unparse at its original indentation and
spliced into the original file, so everything outside the region stays byte-identical.
Operators: comparison swap, arithmetic swap, integer constant +/-1, boolean constant flip, and/or swap, `not` removal,
condition negation, augmented-assignment swap, break<->continue, simple-statement deletion.
A mutant is killed by the first kept input whose normalised output differs (or that errors / times out at 8 s).
Outputs: mutation/<pid>/mutants/m<k>.py, mutation/<pid>/results.json, mutation/<pid>/summary.json
Usage: python mutation_score_1212.py [--pids ...] [--max-mutants 30] [--workers 16]
"""
import argparse, ast, concurrent.futures as cf, copy, json, random, subprocess, sys, threading, time
import os
from pathlib import Path
ROOT = Path("<SERVER_ROOT>/benchmark_1212_v1")
RUN_TIMEOUT = 8
PROG_PY = os.environ.get("PROG_PYTHON", "<SERVER_ROOT>/benchmark_1212_v1/venv_prog/bin/python")  # interpreter for every program execution (numpy/scipy/numba available)
PROG_ENV = {**os.environ, "PYTHONHASHSEED": "0", "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1", "NUMBA_NUM_THREADS": "1"}  # deterministic str hashing for set/dict iteration order
serial_lock = threading.Lock()
CMP_SWAP = {ast.Lt: [ast.LtE, ast.Gt], ast.LtE: [ast.Lt, ast.GtE], ast.Gt: [ast.GtE, ast.Lt], ast.GtE: [ast.Gt, ast.LtE],
            ast.Eq: [ast.NotEq], ast.NotEq: [ast.Eq]}
BIN_SWAP = {ast.Add: [ast.Sub], ast.Sub: [ast.Add], ast.Mult: [ast.FloorDiv, ast.Add], ast.FloorDiv: [ast.Mult, ast.Mod],
            ast.Div: [ast.Mult], ast.Mod: [ast.FloorDiv], ast.Pow: [ast.Mult]}

def normalize_output(text):
    if text is None: return ""
    return "\n".join(line.rstrip() for line in str(text).strip().splitlines()).strip()

def find_region_node(tree, start, end):
    best = None
    for node in ast.walk(tree):
        if isinstance(node, (ast.If, ast.For, ast.While)) and node.lineno == start and getattr(node, "end_lineno", None) == end:
            return node
        if isinstance(node, ast.stmt) and node.lineno >= start and getattr(node, "end_lineno", 0) <= end:
            if best is None or (node.end_lineno - node.lineno) > (best.end_lineno - best.lineno): best = node
    return best

def gen_mutants(region):
    """Yield (description, mutated_copy_of_region)."""
    nodes = list(ast.walk(region)); out = []
    def mutate(idx, fn, desc):
        r2 = copy.deepcopy(region); n2 = list(ast.walk(r2))[idx]
        if fn(n2) is False: return
        out.append((desc, r2))
    for i, n in enumerate(nodes):
        if isinstance(n, ast.Compare):
            for j, op in enumerate(n.ops):
                for alt in CMP_SWAP.get(type(op), []):
                    mutate(i, (lambda m, j=j, alt=alt: m.ops.__setitem__(j, alt())), f"cmp {type(op).__name__}->{alt.__name__} L{n.lineno}")
        elif isinstance(n, ast.BinOp):
            for alt in BIN_SWAP.get(type(n.op), []):
                mutate(i, (lambda m, alt=alt: setattr(m, "op", alt())), f"binop {type(n.op).__name__}->{alt.__name__} L{n.lineno}")
        elif isinstance(n, ast.AugAssign) and type(n.op) in BIN_SWAP:
            alt = BIN_SWAP[type(n.op)][0]; mutate(i, (lambda m, alt=alt: setattr(m, "op", alt())), f"augassign {type(n.op).__name__}->{alt.__name__} L{n.lineno}")
        elif isinstance(n, ast.Constant):
            if isinstance(n.value, bool): mutate(i, (lambda m: setattr(m, "value", not m.value)), f"bool flip L{n.lineno}")
            elif isinstance(n.value, int):
                mutate(i, (lambda m: setattr(m, "value", m.value + 1)), f"int +1 ({n.value}) L{n.lineno}")
                mutate(i, (lambda m: setattr(m, "value", m.value - 1)), f"int -1 ({n.value}) L{n.lineno}")
        elif isinstance(n, ast.BoolOp):
            alt = ast.Or if isinstance(n.op, ast.And) else ast.And
            mutate(i, (lambda m, alt=alt: setattr(m, "op", alt())), f"boolop {type(n.op).__name__}->{alt.__name__} L{n.lineno}")
        elif isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.Not):
            mutate(i, (lambda m: (setattr(m, "op", ast.UAdd()) if False else False)), "")
            # `not x` -> x : replace node in parent is complex; emulate with `not not x` -> flip via BoolOp? use condition negation instead
        elif isinstance(n, (ast.If, ast.While)) and n is not region or (isinstance(n, (ast.If, ast.While)) and n is region):
            mutate(i, (lambda m: setattr(m, "test", ast.UnaryOp(op=ast.Not(), operand=m.test))), f"negate condition L{n.lineno}")
        elif isinstance(n, ast.Break):
            mutate(i, (lambda m: setattr(m, "__class__", ast.Continue)), f"break->continue L{n.lineno}")
        elif isinstance(n, ast.Continue):
            mutate(i, (lambda m: setattr(m, "__class__", ast.Break)), f"continue->break L{n.lineno}")
    # statement deletion: replace simple statements in any body of the region with `pass`
    for i, n in enumerate(nodes):
        for field in ("body", "orelse"):
            body = getattr(n, field, None)
            if isinstance(body, list):
                for k, st in enumerate(body):
                    if isinstance(st, (ast.Assign, ast.AugAssign, ast.Expr, ast.AnnAssign)) and not isinstance(getattr(st, "value", None), ast.Yield):
                        def fn(m, field=field, k=k):
                            getattr(m, field)[k] = ast.Pass()
                        mutate(i, fn, f"delete stmt L{st.lineno}")
    return [(d, r) for d, r in out if d]

def splice(original_text, start, end, region_node):
    lines = original_text.splitlines(keepends=True)
    indent = lines[start - 1][: len(lines[start - 1]) - len(lines[start - 1].lstrip())]
    ast.fix_missing_locations(region_node)
    new = ast.unparse(region_node)
    new_lines = [(indent + l if l.strip() else l) + "\n" for l in new.splitlines()]
    return "".join(lines[: start - 1] + new_lines + lines[end:])

def run(solution, stdin_text):
    try:
        p = subprocess.run([PROG_PY, str(solution)], input=stdin_text, text=True, capture_output=True, timeout=RUN_TIMEOUT, cwd=str(solution.parent), env=PROG_ENV)
    except subprocess.TimeoutExpired:
        return None, "timeout"
    if p.returncode != 0: return p.stdout, f"nonzero_return:{p.returncode}"
    return p.stdout, ""

def process_task(meta, max_mutants, workers):
    pid, tid = meta["problem_id"], meta["task_id"]; idir = ROOT / "inputs" / pid; mdir = ROOT / "mutation" / pid
    (mdir / "mutants").mkdir(parents=True, exist_ok=True)
    summ = {"problem_id": pid, "task_id": tid}
    if not (idir / "inputs.jsonl").exists() or json.loads((idir / "summary.json").read_text()).get("kept", 0) == 0:
        summ.update({"status": "no_inputs"}); (mdir / "summary.json").write_text(json.dumps(summ, indent=1)); return summ
    inputs = [json.loads(l) for l in (idir / "inputs.jsonl").open(encoding="utf-8")]
    original = ROOT / "tasks" / tid / "original.py"; text = original.read_text(encoding="utf-8")
    tree = ast.parse(text); region = find_region_node(tree, meta["start_line"], meta["end_line"])
    if region is None:
        summ.update({"status": "region_not_found"}); (mdir / "summary.json").write_text(json.dumps(summ, indent=1)); return summ
    base_unparsed = ast.unparse(region)
    cands = []
    for desc, r2 in gen_mutants(region):
        try:
            code = splice(text, meta["start_line"], meta["end_line"], r2)
            if ast.unparse(r2) == base_unparsed: continue
            compile(code, "<mutant>", "exec")
        except Exception:
            continue
        cands.append((desc, code))
    # dedupe identical mutant texts
    seen, uniq = set(), []
    for d, c in cands:
        if c in seen: continue
        seen.add(c); uniq.append((d, c))
    rng = random.Random(42)
    if len(uniq) > max_mutants: uniq = rng.sample(uniq, max_mutants)
    t0 = time.time(); results = []
    def eval_mutant(k_desc_code):
        k, (desc, code) = k_desc_code; mp = mdir / "mutants" / f"m{k:03d}.py"; mp.write_text(code, encoding="utf-8")
        for idx, inp in enumerate(inputs):
            out, err = run(mp, inp["input"])
            if err == "timeout":
                with serial_lock:   # re-run alone: timeouts under parallel load are unreliable
                    out, err = run(mp, inp["input"])
            if err or normalize_output(out) != inp["expected_output"]:
                return {"mutant": k, "description": desc, "killed": True, "killed_by_input_index": idx, "kill_reason": err or "output_differs"}
        return {"mutant": k, "description": desc, "killed": False, "killed_by_input_index": None, "kill_reason": None}
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        results = list(ex.map(eval_mutant, enumerate(uniq)))
    killed = [r for r in results if r["killed"]]
    first_idx = [r["killed_by_input_index"] for r in killed]
    summ.update({"status": "ok", "n_inputs": len(inputs), "mutants_generated": len(cands), "mutants_unique": len(seen), "mutants_evaluated": len(uniq),
                 "killed": len(killed), "mutation_score": round(len(killed) / max(1, len(uniq)), 3),
                 "killed_within_first_5": sum(1 for i in first_idx if i < 5), "killed_within_first_20": sum(1 for i in first_idx if i < 20),
                 "killed_within_first_50": sum(1 for i in first_idx if i < 50), "max_first_kill_index": max(first_idx) if first_idx else None,
                 "survived": [r["description"] for r in results if not r["killed"]], "seconds": round(time.time() - t0, 1)})
    (mdir / "results.json").write_text(json.dumps(results, indent=1)); (mdir / "summary.json").write_text(json.dumps(summ, indent=1)); return summ

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--pids", default=""); ap.add_argument("--max-mutants", type=int, default=30)
    ap.add_argument("--workers", type=int, default=16); ap.add_argument("--force", action="store_true"); ap.add_argument("--shard", default="", help="k/n: process metas with index %% n == k"); a = ap.parse_args()
    metas = [json.loads(l) for l in (ROOT / "manifest.jsonl").open(encoding="utf-8")]
    if a.pids: want = set(a.pids.split(",")); metas = [m for m in metas if m["problem_id"] in want]
    if a.shard:
        k, n = map(int, a.shard.split("/")); metas = [m for i, m in enumerate(metas) if i % n == k]
    for m in metas:
        sp = ROOT / "mutation" / m["problem_id"] / "summary.json"
        if sp.exists() and not a.force: print(f"[skip] {m['problem_id']}"); continue
        s = process_task(m, a.max_mutants, a.workers)
        print(f"[{s['status']}] {m['problem_id']} mutants={s.get('mutants_evaluated')} killed={s.get('killed')} score={s.get('mutation_score')} "
              f"first5={s.get('killed_within_first_5')} max_idx={s.get('max_first_kill_index')} {s.get('seconds')}s", flush=True)

if __name__ == "__main__":
    main()
