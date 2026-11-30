#!/usr/bin/env python3
"""W7: syntactic-equivalence proxy for completion difficulty on all 1,212 pool programs.
For each model and task, the stored raw completion is extracted and spliced exactly as the judge does
(kit extractor make_variants/replace_mask_line); a task is AST-exact when any variant yields a program whose AST equals
the original's (ast.dump without positions: comments/whitespace ignored). Compares the 588 benchmark problems, the 526
dead-region programs and the 98 other exclusions; on the 588 the proxy is cross-tabulated with the behavioural verdict.
Writes results/ast_exact_<fam>.csv and results/ast_exact_summary.json."""
import ast, csv, importlib.util, json, collections
from pathlib import Path
C = Path("<SERVER_ROOT>"); B = C / "benchmark_1212_v1"; ROOT = C / "w7_dead_regions_v1"
KIT = C / "common_solved_kit_final91" / "scripts"
spec = importlib.util.spec_from_file_location("extractor_unified", KIT / "58a_extract_unified_final454.py")
ex = importlib.util.module_from_spec(spec); spec.loader.exec_module(ex)
FAMS = ["qwen", "claude", "gpt", "glm"]

metas = {json.loads(l)["problem_id"]: json.loads(l) for l in (B / "manifest.jsonl").open(encoding="utf-8")}
group = {}
for p in metas:
    s = json.loads((B / "inputs" / p / "summary.json").read_text())
    group[p] = "bench588" if (s.get("status") == "ok" and s.get("kept") == 200) else ("dead526" if s.get("status") == "no_covering_input" else "other")
print(collections.Counter(group.values()))
judge = {f: {json.loads(l)["problem_id"]: json.loads(l) for l in (B / "results" / f"judge_{f}.jsonl").open()} for f in FAMS}

def dump(code):
    return ast.dump(ast.parse(code), include_attributes=False)

summ = {}
for f in FAMS:
    rows = []
    for p in sorted(metas):
        m = metas[p]; tid = m["task_id"]
        raw_p = B / "generation" / f / tid / "raw_completion.txt"
        orig = (B / "tasks" / tid / "original.py").read_text(errors="replace"); masked = (B / "tasks" / tid / "masked.py").read_text(errors="replace")
        try:
            od = dump(orig)
        except SyntaxError:
            od = None
        exact = parses = False; nvar = 0
        if raw_p.exists() and od is not None:
            raw = ex.safe_read(raw_p)
            for name, frag in ex.make_variants(raw, masked):
                nvar += 1
                try:
                    d = dump(ex.replace_mask_line(masked, frag))
                except SyntaxError:
                    continue
                parses = True
                if d == od:
                    exact = True; break
        j = judge[f].get(p, {})
        rows.append({"problem_id": p, "task_id": tid, "group": group[p], "node_type": m["node_type"], "mask_position_bin": m["mask_position_bin"],
                     "n_variants": nvar, "parses": parses, "ast_exact": exact, "judged_correct": j.get("correct", "") if group[p] == "bench588" else ""})
    with (ROOT / "results" / f"ast_exact_{f}.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    s = {}
    for g in ("bench588", "dead526", "other"):
        rs = [r for r in rows if r["group"] == g]
        s[g] = {"n": len(rs), "ast_exact": sum(r["ast_exact"] for r in rs), "parses": sum(r["parses"] for r in rs),
                "ast_exact_pct": round(100 * sum(r["ast_exact"] for r in rs) / len(rs), 1),
                "by_node_type": {t: [sum(r["ast_exact"] for r in rs if r["node_type"] == t), sum(1 for r in rs if r["node_type"] == t)] for t in ("If", "For", "While")}}
    rb = [r for r in rows if r["group"] == "bench588"]
    s["bench588"]["correct"] = sum(1 for r in rb if r["judged_correct"] is True)
    s["bench588"]["exact_and_correct"] = sum(1 for r in rb if r["ast_exact"] and r["judged_correct"] is True)
    s["bench588"]["exact_and_wrong"] = sum(1 for r in rb if r["ast_exact"] and r["judged_correct"] is not True)
    s["bench588"]["correct_not_exact"] = sum(1 for r in rb if (not r["ast_exact"]) and r["judged_correct"] is True)
    summ[f] = s
    print(f, json.dumps({g: {k: v for k, v in s[g].items() if k != "by_node_type"} for g in s}))
(ROOT / "results" / "ast_exact_summary.json").write_text(json.dumps(summ, indent=1))
print("AST EXACT DONE")
