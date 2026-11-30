#!/usr/bin/env python3
"""W7: characterise the 526 programs excluded for a dead (never executing) masked region.

For every pool program whose inputs/<pid>/summary.json has status == "no_covering_input" (accepted generator, mask never
executed in 10,000 traced draws), this script
  1. collects inputs: the CodeNet sample input, the generator's EXAMPLES and N_DRAW drawn inputs (seed 42, venv_tr),
  2. runs the original program on each (venv_prog, RUN_TIMEOUT s) under run_cov.py and takes the union of executed lines,
  3. locates the masked statement in the AST and walks its chain of enclosing statements from the module down; the first
     enclosing block that is never entered (or, if every block is entered, the position of the statement inside its block)
     gives the cause of unreachability, with sub-categories (function never referenced, constant condition, ...),
  4. writes results/dead_regions.csv (one row per program), results/dead_regions_summary.json and
     results/dead_regions_samples.txt (the generator's own explanation next to the automatic class, for manual checking).
Usage: python classify_dead_regions.py [--workers 32] [--n-draw 25] [--limit N]
"""
import argparse, ast, collections, csv, json, os, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

C = Path("<SERVER_ROOT>")
B = C / "benchmark_1212_v1"
ROOT = C / "w7_dead_regions_v1"
HERE = Path(__file__).resolve().parent
PROG_PY = str(B / "venv_prog" / "bin" / "python")
TR_PY = str(B / "venv_tr" / "bin" / "python")
PROG_ENV = {**os.environ, "PYTHONHASHSEED": "0", "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1",
            "MKL_NUM_THREADS": "1", "NUMBA_NUM_THREADS": "1"}
RUN_TIMEOUT = 8
MAX_INPUT_CHARS = 200_000
EXIT_FUNCS = {"exit", "quit"}
EXIT_ATTRS = {("sys", "exit"), ("os", "_exit"), ("os", "abort")}
COMPOUND = (ast.If, ast.For, ast.While, ast.Try, ast.With, ast.AsyncFor, ast.AsyncWith)
try:
    COMPOUND = COMPOUND + (ast.TryStar,)
except AttributeError:
    pass
try:
    COMPOUND = COMPOUND + (ast.Match,)
except AttributeError:
    pass


def log(*a):
    print(time.strftime("[%H:%M:%S]"), *a, flush=True)


# ----------------------------------------------------------------------------- inputs and coverage
def draw_inputs(pid, n_draw, seed=42):
    out = ROOT / "cov" / pid / "inputs.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    if not out.exists():
        try:
            subprocess.run([TR_PY, str(HERE / "draw_inputs.py"), str(B / "strategies" / pid / "strategy.py"), str(n_draw),
                            str(seed), str(out)], timeout=600, capture_output=True, text=True, env=PROG_ENV)
        except subprocess.TimeoutExpired:
            pass
    res = json.loads(out.read_text()) if out.exists() else {"examples": [], "drawn": [], "error": "draw_timeout"}
    inputs = []
    sample = B / "seeds" / "codenet_io" / pid / "input.txt"
    if sample.exists():
        inputs.append(("codenet", sample.read_text(errors="replace")))
    inputs += [("example", e) for e in res.get("examples", [])]
    inputs += [("drawn", d) for d in res.get("drawn", [])]
    seen, uniq = set(), []
    for k, s in inputs:
        if s in seen or len(s) > MAX_INPUT_CHARS:
            continue
        seen.add(s); uniq.append((k, s))
    return uniq, res.get("error")


def run_cov(original, stdin_text):
    t0 = time.time()
    try:
        p = subprocess.run([PROG_PY, str(HERE / "run_cov.py"), str(original)], input=stdin_text, text=True,
                           capture_output=True, timeout=RUN_TIMEOUT, env=PROG_ENV, errors="replace")
    except subprocess.TimeoutExpired as e:
        err = e.stderr if isinstance(e.stderr, str) else (e.stderr or b"").decode("utf-8", "replace")
        lines = set()
        for l in err.splitlines():
            if l.startswith("@@COV "):
                lines = set(json.loads(l[6:])["lines"])
        return {"exit": "timeout", "lines": lines, "seconds": time.time() - t0}
    tr = next((l for l in reversed(p.stderr.splitlines()) if l.startswith("@@COV ")), None)
    if tr is None:
        return {"exit": "trace_missing", "lines": set(), "seconds": time.time() - t0}
    d = json.loads(tr[6:])
    return {"exit": d["exit"], "lines": set(d["lines"]), "seconds": time.time() - t0}


# ----------------------------------------------------------------------------- AST helpers
def span(node):
    return range(node.lineno, getattr(node, "end_lineno", node.lineno) + 1)


def reached(node, cov):
    return any(l in cov for l in span(node))


def block_entered(stmts, cov):
    return any(reached(s, cov) for s in stmts)


def find_mask_node(tree, start, end, node_type):
    kinds = {"If": ast.If, "For": ast.For, "While": ast.While}
    exact = [n for n in ast.walk(tree) if isinstance(n, (ast.If, ast.For, ast.While))
             and n.lineno == start and getattr(n, "end_lineno", None) == end]
    if exact:
        pref = [n for n in exact if isinstance(n, kinds.get(node_type, ast.stmt))]
        return (pref or exact)[0], "exact"
    loose = [n for n in ast.walk(tree) if isinstance(n, kinds.get(node_type, (ast.If, ast.For, ast.While))) and n.lineno == start]
    if loose:
        return loose[0], "lineno"
    return None, "not_found"


def parent_map(tree):
    pm = {}
    for node in ast.walk(tree):
        for ch in ast.iter_child_nodes(node):
            pm[ch] = node
    return pm


def container_field(parent, child):
    for name, val in ast.iter_fields(parent):
        if isinstance(val, list) and any(v is child for v in val):
            return name, val
    return None, None


def is_exit_call(stmt):
    if not isinstance(stmt, ast.Expr) or not isinstance(stmt.value, ast.Call):
        return False
    f = stmt.value.func
    if isinstance(f, ast.Name) and f.id in EXIT_FUNCS:
        return True
    if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) and (f.value.id, f.attr) in EXIT_ATTRS:
        return True
    return False


def contains_leave(node):
    """Does the statement contain a return/raise/exit anywhere (not inside a nested def)?"""
    for n in ast.walk(node):
        if isinstance(n, (ast.Return, ast.Raise)):
            return True
        if isinstance(n, ast.Expr) and is_exit_call(n):
            return True
    return False


def module_constant_names(tree):
    """Names bound at module level only to constants (DEBUG = False)."""
    binds = collections.defaultdict(list)
    for s in tree.body:
        if isinstance(s, ast.Assign):
            for t in s.targets:
                if isinstance(t, ast.Name):
                    binds[t.id].append(s.value)
        elif isinstance(s, ast.AnnAssign) and isinstance(s.target, ast.Name) and s.value is not None:
            binds[s.target.id].append(s.value)
    const = set()
    for name, vals in binds.items():
        if all(isinstance(v, ast.Constant) or (isinstance(v, ast.UnaryOp) and isinstance(v.operand, ast.Constant)) for v in vals):
            const.add(name)
    # any other rebinding anywhere in the file (augassign, for target, nested assign) disqualifies
    for n in ast.walk(tree):
        if isinstance(n, (ast.AugAssign,)) and isinstance(n.target, ast.Name):
            const.discard(n.target.id)
        if isinstance(n, ast.For) and isinstance(n.target, ast.Name):
            const.discard(n.target.id)
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for s in ast.walk(n):
                if isinstance(s, (ast.Assign,)):
                    for t in s.targets:
                        if isinstance(t, ast.Name):
                            const.discard(t.id)
                if isinstance(s, ast.Global):
                    for nm in s.names:
                        const.discard(nm)
    return const


def constant_test(test, const_names):
    def is_const(e):
        if isinstance(e, ast.Constant):
            return True
        if isinstance(e, ast.Name) and e.id in const_names:
            return True
        if isinstance(e, ast.UnaryOp):
            return is_const(e.operand)
        if isinstance(e, ast.BoolOp):
            return all(is_const(v) for v in e.values)
        if isinstance(e, ast.Compare):
            return is_const(e.left) and all(is_const(c) for c in e.comparators)
        if isinstance(e, ast.BinOp):
            return is_const(e.left) and is_const(e.right)
        return False
    return is_const(test)


def test_reads_input(test, tree):
    """Heuristic: does the condition mention a name that is (transitively) read from stdin? We only check direct markers."""
    src = ast.unparse(test)
    return any(k in src for k in ("input(", "stdin", "readline", "sys.argv"))


def func_refs(tree, fnode, pm):
    """Lines where the function/method name is referenced, excluding its own def line and its own body."""
    name = fnode.name
    own = set(span(fnode))
    refs = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Name) and n.id == name and n.lineno not in own:
            refs.append(n.lineno)
        elif isinstance(n, ast.Attribute) and n.attr == name and n.lineno not in own:
            refs.append(n.lineno)
    return sorted(set(refs))


def stmt_lines(tree):
    lines = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.stmt) and not isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            lines.add(n.lineno)
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            lines.add(n.lineno)
    return lines


# ----------------------------------------------------------------------------- classification
def classify(tree, mask, pm, cov, exits):
    """Returns dict(cause, sub, level, detail, chain)."""
    const_names = module_constant_names(tree)
    chain = []
    n = mask
    while n in pm:
        n = pm[n]; chain.append(n)
    chain.reverse()  # Module ... parent
    chain_desc = ">".join(type(a).__name__ for a in chain[1:]) or "Module"
    path = chain + [mask]
    for i in range(len(chain)):
        anc, child = path[i], path[i + 1]
        field, block = container_field(anc, child)
        if block is None:  # child is e.g. the 'test' expression? cannot happen for statements
            return dict(cause="unclassified", sub="no container", level=type(anc).__name__, detail="", chain=chain_desc)
        entered = block_entered(block, cov)
        anc_name = type(anc).__name__
        if not entered:
            # the block holding `child` was never entered: the cause lies at `anc`
            if isinstance(anc, (ast.FunctionDef, ast.AsyncFunctionDef)):
                is_method = isinstance(pm.get(anc), ast.ClassDef)
                refs = func_refs(tree, anc, pm)
                if not refs:
                    sub = "never referenced anywhere in the file"
                elif not any(l in cov for l in refs):
                    sub = "referenced only in code that itself never executes"
                else:
                    sub = "referenced on an executed line, but never called"
                owner = f"{pm[anc].name}.{anc.name}" if is_method else anc.name
                return dict(cause="method never called" if is_method else "function never called", sub=sub,
                            level=anc_name, detail=f"{owner} ({len(refs)} reference lines)", chain=chain_desc)
            if isinstance(anc, ast.If):
                src = ast.unparse(anc.test)[:120]
                if field == "body":
                    cause = "if-branch never taken"
                else:
                    cause = "else-branch never taken (condition always true)"
                if constant_test(anc.test, const_names):
                    sub = "constant condition"
                elif test_reads_input(anc.test, tree):
                    sub = "condition reads the input directly"
                else:
                    sub = "input-dependent condition, never satisfied by a valid input"
                return dict(cause=cause, sub=sub, level=anc_name, detail=f"if {src}", chain=chain_desc)
            if isinstance(anc, (ast.For, ast.While, ast.AsyncFor)):
                src = (ast.unparse(anc.test) if isinstance(anc, ast.While) else f"{ast.unparse(anc.target)} in {ast.unparse(anc.iter)}")[:120]
                if field == "body":
                    cause = "loop body never entered"
                    sub = "constant condition" if isinstance(anc, ast.While) and constant_test(anc.test, const_names) else "zero iterations on every valid input"
                else:
                    cause = "loop else-clause never reached (loop always exits by break/return)"
                    sub = ""
                return dict(cause=cause, sub=sub, level=anc_name, detail=f"{anc_name.lower()} {src}", chain=chain_desc)
            if isinstance(anc, ast.ExceptHandler) or (isinstance(anc, ast.Try) and field == "handlers"):
                return dict(cause="exception handler never triggered", sub="", level="Try", detail=ast.unparse(anc.type)[:80] if isinstance(anc, ast.ExceptHandler) and anc.type is not None else "", chain=chain_desc)
            if isinstance(anc, ast.Try):
                return dict(cause=f"try {field} never reached", sub="", level="Try", detail="", chain=chain_desc)
            if isinstance(anc, ast.ClassDef):
                return dict(cause="class body never executed", sub="", level=anc_name, detail=anc.name, chain=chain_desc)
            if isinstance(anc, ast.Module):
                return dict(cause="program never ran", sub="", level="Module", detail=";".join(sorted(set(exits))), chain=chain_desc)
            return dict(cause=f"{anc_name} {field} never entered", sub="", level=anc_name, detail="", chain=chain_desc)
        # block entered. Is `child` reached?
        if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            if not reached(child, cov):
                pass  # def line not executed: fall through to the sibling analysis below
            else:
                continue
        elif reached(child, cov):
            continue
        # child is inside an entered block but never reached: look at the preceding siblings
        idx = next(k for k, s in enumerate(block) if s is child)
        prev = block[:idx]
        covered_prev = [s for s in prev if reached(s, cov)]
        where = "module level" if isinstance(anc, ast.Module) else f"inside {anc_name}"
        if not covered_prev:
            return dict(cause="unreached inside an entered block", sub="no preceding statement executed", level=anc_name,
                        detail=where, chain=chain_desc)
        last = covered_prev[-1]
        if isinstance(last, (ast.Return, ast.Raise, ast.Break, ast.Continue)):
            return dict(cause="code after an unconditional return/raise/break/continue", sub=type(last).__name__.lower(),
                        level=anc_name, detail=where, chain=chain_desc)
        if is_exit_call(last):
            return dict(cause="code after an unconditional exit()", sub=ast.unparse(last)[:60], level=anc_name, detail=where, chain=chain_desc)
        if isinstance(last, COMPOUND):
            if contains_leave(last):
                sub = "preceding compound statement always leaves (return/exit/raise inside)"
            elif isinstance(last, ast.While) and constant_test(last.test, const_names):
                sub = "preceding infinite loop never falls through"
            else:
                sub = "preceding compound statement never completes normally"
            return dict(cause="code after a statement that never completes normally", sub=sub, level=anc_name,
                        detail=f"{where}; after {type(last).__name__.lower()} at line {last.lineno}", chain=chain_desc)
        exc = collections.Counter(e for e in exits if e.startswith("exception") or e == "timeout")
        if exc and len(exc) == len(exits):
            return dict(cause="preceding statement fails on every input", sub=";".join(f"{k}:{v}" for k, v in exc.most_common(3)),
                        level=anc_name, detail=f"{where}; last executed statement line {last.lineno}", chain=chain_desc)
        return dict(cause="unclassified", sub="block entered, earlier simple statement executed, program continued",
                    level=anc_name, detail=f"{where}; last executed line {last.lineno}; exits {dict(collections.Counter(exits))}", chain=chain_desc)
    return dict(cause="unclassified", sub="mask reached?", level="", detail="", chain=chain_desc)


def gen_note(pid, rec):
    k = len(rec.get("rounds") or []) - 1
    for cand in (B / "strategies" / pid / f"raw_response_{k}.txt", B / "strategies" / pid / "raw_response_0.txt"):
        if cand.exists():
            txt = cand.read_text(errors="replace")
            head = txt.split("```")[0].strip()
            return " ".join(head.split())[:600]
    return ""


# ----------------------------------------------------------------------------- driver
def one(pid, meta, n_draw):
    tid = meta["task_id"]
    original = B / "tasks" / tid / "original.py"
    src = original.read_text(errors="replace")
    row = {"problem_id": pid, "task_id": tid, "node_type": meta["node_type"], "parent_node_type": meta["parent_node_type"],
           "start_line": meta["start_line"], "end_line": meta["end_line"], "mask_line_count": meta["mask_line_count"],
           "total_source_loc": meta["total_source_loc"], "mask_position_bin": meta["mask_position_bin"]}
    try:
        tree = ast.parse(src)
    except SyntaxError as e:
        row.update(cause="original does not parse", sub=str(e)[:80], level="", detail="", chain="", n_inputs=0, n_ok=0,
                   n_exc=0, n_timeout=0, mask_hit=False, covered_stmt_lines=0, stmt_lines=0, dead_fraction=None, match="", gen_note="")
        return row
    mask, how = find_mask_node(tree, meta["start_line"], meta["end_line"], meta["node_type"])
    inputs, derr = draw_inputs(pid, n_draw)
    cov, exits, secs = set(), [], 0.0
    for kind, s in inputs:
        r = run_cov(original, s)
        cov |= r["lines"]; exits.append(r["exit"]); secs += r["seconds"]
    mask_hit = any(meta["start_line"] <= l <= meta["end_line"] for l in cov)
    sl = stmt_lines(tree)
    row.update(n_inputs=len(inputs), n_ok=sum(e in ("ok", "systemexit") for e in exits),
               n_exc=sum(e.startswith("exception") or e.startswith("systemexit:") for e in exits), n_timeout=sum(e == "timeout" for e in exits),
               mask_hit=mask_hit, covered_stmt_lines=len(sl & cov), stmt_lines=len(sl),
               dead_fraction=round(1 - len(sl & cov) / len(sl), 3) if sl else None, match=how, draw_error=derr or "", seconds=round(secs, 1))
    if mask is None:
        row.update(cause="mask statement not found in AST", sub="", level="", detail="", chain="")
    elif mask_hit:
        row.update(cause="MASK EXECUTED (contradicts construction)", sub="", level="", detail="", chain="")
    elif not cov:
        row.update(cause="program never ran", sub=";".join(sorted(set(exits))) or "no inputs", level="Module", detail="", chain="")
    else:
        row.update(classify(tree, mask, parent_map(tree), cov, exits))
    rec = json.loads((B / "strategies" / pid / "record.json").read_text())
    row["gen_note"] = gen_note(pid, rec)
    (ROOT / "cov" / pid).mkdir(parents=True, exist_ok=True)
    (ROOT / "cov" / pid / "coverage.json").write_text(json.dumps({"covered_lines": sorted(cov), "exits": exits, "n_inputs": len(inputs)}))
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=32)
    ap.add_argument("--n-draw", type=int, default=25)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--pids", nargs="*")
    a = ap.parse_args()
    metas = {}
    for l in (B / "manifest.jsonl").open(encoding="utf-8"):
        m = json.loads(l); metas[m["problem_id"]] = m
    dead = []
    for pid in sorted(metas):
        s = json.loads((B / "inputs" / pid / "summary.json").read_text())
        if s.get("status") == "no_covering_input":
            dead.append(pid)
    log(f"dead-region programs: {len(dead)}")
    if a.pids:
        dead = [p for p in dead if p in set(a.pids)]
    if a.limit:
        dead = dead[:a.limit]
    (ROOT / "results").mkdir(parents=True, exist_ok=True)
    rows = []
    with ThreadPoolExecutor(a.workers) as ex:
        futs = {ex.submit(one, p, metas[p], a.n_draw): p for p in dead}
        for k, f in enumerate(futs, 1):
            try:
                r = f.result()
            except Exception as e:  # noqa
                r = {"problem_id": futs[f], "task_id": metas[futs[f]]["task_id"], "cause": "SCRIPT ERROR", "sub": f"{type(e).__name__}: {e}"[:200]}
            rows.append(r)
            if k % 25 == 0 or k == len(futs):
                log(f"{k}/{len(futs)} done; last {r['problem_id']}: {r.get('cause')} | {r.get('sub')}")
    rows.sort(key=lambda r: r["problem_id"])
    cols = ["problem_id", "task_id", "node_type", "parent_node_type", "start_line", "end_line", "mask_line_count", "total_source_loc",
            "mask_position_bin", "n_inputs", "n_ok", "n_exc", "n_timeout", "mask_hit", "covered_stmt_lines", "stmt_lines", "dead_fraction",
            "match", "draw_error", "seconds", "level", "cause", "sub", "detail", "chain", "gen_note"]
    out = ROOT / "results" / "dead_regions.csv"
    with out.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore"); w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})
    summ = {"n": len(rows), "cause": dict(collections.Counter(r.get("cause") for r in rows).most_common()),
            "cause_sub": {f"{r_c} | {r_s}": v for (r_c, r_s), v in collections.Counter((r.get("cause"), r.get("sub")) for r in rows).most_common()},
            "level": dict(collections.Counter(r.get("level") for r in rows).most_common()),
            "mask_hit_any": sum(1 for r in rows if r.get("mask_hit")),
            "inputs_per_program": {"min": min(r.get("n_inputs", 0) for r in rows), "mean": round(sum(r.get("n_inputs", 0) for r in rows) / max(1, len(rows)), 1)},
            "draw_errors": sum(1 for r in rows if r.get("draw_error")),
            "node_type_by_cause": {c: dict(collections.Counter(r["node_type"] for r in rows if r.get("cause") == c)) for c in set(r.get("cause") for r in rows)}}
    (ROOT / "results" / "dead_regions_summary.json").write_text(json.dumps(summ, indent=1))
    with (ROOT / "results" / "dead_regions_samples.txt").open("w") as fh:
        for r in rows:
            fh.write(f"=== {r['problem_id']} {r.get('node_type')} L{r.get('start_line')}-{r.get('end_line')} | {r.get('cause')} | {r.get('sub')} | {r.get('detail')}\n")
            fh.write(f"    chain: {r.get('chain')}  inputs={r.get('n_inputs')} ok={r.get('n_ok')} exc={r.get('n_exc')} to={r.get('n_timeout')} dead_frac={r.get('dead_fraction')}\n")
            fh.write(f"    generator: {r.get('gen_note', '')[:400]}\n")
    log(json.dumps(summ["cause"], indent=1))
    log("DEAD REGIONS DONE")


if __name__ == "__main__":
    main()
