#!/usr/bin/env python3
"""
Stage 5: enumerate valid mask candidates.

A candidate is a COMPLETE ast.If / ast.For / ast.While node whose physical span
    mask_line_count = end_lineno - lineno + 1
satisfies 10 <= mask_line_count <= 20. Partial nodes and arbitrary source slices
are never considered.

Post-mask 11-category visibility
--------------------------------
masked.py contains a literal [MASK] token, so it is not parseable and an AST
detector cannot be re-run on it. Instead this stage records, for every category,
the set of SOURCE LINE NUMBERS that provide evidence for that category in the
original program. A category is "still visible" after masking iff it has at least
one evidence line outside the masked span [lineno, end_lineno].

Both the LEGACY (previous 198-task dataset) and SPEC (current brief) definitions
are evaluated, and a candidate is marked as preserving the categories only when
BOTH agree - the same intersection rule adopted in Stage 4.

Inputs (read-only): stage04_all11_original.jsonl, data/source_cache/stage04_sources.jsonl
No corpus access is required; Stage 4 cached and sha256-verified every source.
"""
from __future__ import annotations

import ast
import io
import json
import sys
import time
import tokenize
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pipeline_io import VerifiedJsonlWriter, write_text_verified  # noqa: E402

DS = Path("/ourdisk/hpc/synergy/research6302/dont_archive/dataset")
MAN = DS / "intermediate_manifests"
REPORTS = DS / "reports"
FIN = DS / "data" / "final_benchmark" / "new_5M_maskcovered_dataset"

IN_PASS = MAN / "stage04_all11_original.jsonl"
IN_SRC = DS / "data" / "source_cache" / "stage04_sources.jsonl"
OUT = MAN / "stage05_mask_candidates.jsonl"

MASK_MIN, MASK_MAX = 10, 20
CATS = ["import_statements", "global_declarations", "function_class_signatures",
        "conditional_headers", "loop_headers", "io_statements",
        "return_control_transfer", "assignment_expression_operations",
        "comments", "blank_lines", "whitespace_formatting"]

INPUT_LIKE = {"input", "sys.stdin.readline", "stdin.readline", "readline",
              "sys.stdin.read", "stdin.read", "read"}
OUTPUT_LIKE = {"print", "sys.stdout.write", "stdout.write", "write"}
EXIT_LIKE = {"exit", "quit", "sys.exit", "os._exit"}
BLOCK_NODES = (ast.If, ast.For, ast.AsyncFor, ast.While, ast.FunctionDef,
               ast.AsyncFunctionDef, ast.ClassDef, ast.With, ast.AsyncWith,
               ast.Try, ast.ExceptHandler)


def call_name(node):
    f = node.func
    if isinstance(f, ast.Name):
        return f.id
    if isinstance(f, ast.Attribute):
        parts, cur = [], f
        while isinstance(cur, ast.Attribute):
            parts.append(cur.attr)
            cur = cur.value
        if isinstance(cur, ast.Name):
            parts.append(cur.id)
        return ".".join(reversed(parts))
    return ""


def collect_evidence(code, tree):
    """category -> set of evidence line numbers, for LEGACY and SPEC."""
    L = defaultdict(set)   # legacy
    S = defaultdict(set)   # spec
    top = {id(n) for n in tree.body}

    for n in ast.walk(tree):
        ln = getattr(n, "lineno", None)
        if ln is None:
            continue
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            L["import_statements"].add(ln); S["import_statements"].add(ln)
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            L["function_class_signatures"].add(ln); S["function_class_signatures"].add(ln)
        elif isinstance(n, ast.ClassDef):
            S["function_class_signatures"].add(ln)
        elif isinstance(n, ast.If):
            L["conditional_headers"].add(ln); S["conditional_headers"].add(ln)
        elif isinstance(n, ast.IfExp):
            L["conditional_headers"].add(ln)
        elif isinstance(n, (ast.For, ast.AsyncFor, ast.While)):
            L["loop_headers"].add(ln); S["loop_headers"].add(ln)
        elif isinstance(n, ast.Return):
            L["return_control_transfer"].add(ln); S["return_control_transfer"].add(ln)
        elif isinstance(n, (ast.Break, ast.Continue, ast.Raise)):
            S["return_control_transfer"].add(ln)
        elif isinstance(n, ast.Call):
            nm = call_name(n)
            if nm in INPUT_LIKE or nm in OUTPUT_LIKE:
                L["io_statements"].add(ln); S["io_statements"].add(ln)
            if nm in EXIT_LIKE:
                S["return_control_transfer"].add(ln)

        if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
            L["assignment_expression_operations"].add(ln)
            S["assignment_expression_operations"].add(ln)
            if id(n) in top:
                L["global_declarations"].add(ln); S["global_declarations"].add(ln)
        elif isinstance(n, (ast.NamedExpr, ast.BinOp, ast.BoolOp, ast.Compare)):
            L["assignment_expression_operations"].add(ln)
            S["assignment_expression_operations"].add(ln)

    # comments (tokenize), blank lines, legacy whitespace signal
    try:
        for tok in tokenize.generate_tokens(io.StringIO(code).readline):
            if tok.type == tokenize.COMMENT:
                L["comments"].add(tok.start[0]); S["comments"].add(tok.start[0])
    except (tokenize.TokenError, IndentationError):
        for i, ln_ in enumerate(code.splitlines(), 1):
            if ln_.strip().startswith("#"):
                L["comments"].add(i); S["comments"].add(i)

    for i, line in enumerate(code.splitlines(), 1):
        st = line.strip()
        if not st:
            L["blank_lines"].add(i); S["blank_lines"].add(i)
            continue
        if (line.startswith((" ", "\t")) or "\t" in line
                or line.rstrip() != line or "  " in line):
            L["whitespace_formatting"].add(i)

    # SPEC whitespace: header/body line PAIRS proving real block indentation.
    ws_pairs = []
    for n in ast.walk(tree):
        if not isinstance(n, BLOCK_NODES):
            continue
        h = getattr(n, "lineno", None)
        hc = getattr(n, "col_offset", 0)
        if h is None:
            continue
        for attr in ("body", "orelse", "finalbody"):
            blk = getattr(n, attr, None)
            if not blk:
                continue
            b = blk[0]
            if hasattr(b, "lineno") and hasattr(b, "col_offset"):
                if b.lineno > h and b.col_offset > hc:
                    ws_pairs.append((h, b.lineno))
    return L, S, ws_pairs


def visible_all11(ev, ws_pairs, lo, hi, spec):
    """All 11 categories still have evidence outside the masked line span?"""
    for c in CATS:
        if c == "whitespace_formatting" and spec:
            if not any(not (lo <= h <= hi) and not (lo <= b <= hi) for h, b in ws_pairs):
                return False, c
            continue
        lines = ev.get(c, ())
        if not any(not (lo <= x <= hi) for x in lines):
            return False, c
    return True, None


def main():
    start = time.time()
    keep = {}
    with IN_PASS.open(encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            keep[r["source_id"]] = r

    total_programs = len(keep)
    programs_with_candidates = 0
    total_candidates = 0
    node_dist = Counter()
    pos_dist = Counter()
    preserve_dist = Counter()
    per_prog_counts = Counter()
    blocking_cat = Counter()
    span_hist = Counter()
    programs_with_preserving = 0

    with VerifiedJsonlWriter(OUT, "stage05_mask_candidates") as out:
        with IN_SRC.open(encoding="utf-8") as f:
            for line in f:
                s = json.loads(line)
                sid = s["source_id"]
                row = keep.get(sid)
                if row is None:
                    continue
                code = s["source_text"]
                try:
                    tree = ast.parse(code)
                except Exception:  # noqa: BLE001
                    continue

                parent = {}
                for n in ast.walk(tree):
                    for ch in ast.iter_child_nodes(n):
                        parent[id(ch)] = n

                evL, evS, ws_pairs = collect_evidence(code, tree)
                total_loc = row["raw_loc"]
                found = 0
                found_preserving = 0

                for n in ast.walk(tree):
                    if not isinstance(n, (ast.If, ast.For, ast.While)):
                        continue
                    lo = n.lineno
                    hi = getattr(n, "end_lineno", None)
                    if hi is None:
                        continue
                    span = hi - lo + 1
                    if not (MASK_MIN <= span <= MASK_MAX):
                        continue

                    okL, badL = visible_all11(evL, ws_pairs, lo, hi, spec=False)
                    okS, badS = visible_all11(evS, ws_pairs, lo, hi, spec=True)
                    preserves = bool(okL and okS)
                    if not preserves:
                        blocking_cat[badL or badS] += 1

                    mid = (lo + hi) / 2.0
                    rel = mid / total_loc if total_loc else 0.0
                    if rel < 1/3:
                        bin_ = "first_third"
                    elif rel < 2/3:
                        bin_ = "middle_third"
                    else:
                        bin_ = "last_third"

                    p = parent.get(id(n))
                    out.write({
                        "source_id": sid,
                        "problem_id": row["problem_id"],
                        "submission_id": row["submission_id"],
                        "source_file_path": row["file_path"],
                        "sha256_raw": row["sha256_raw"],
                        "node_type": type(n).__name__,
                        "start_line": lo,
                        "end_line": hi,
                        "mask_line_count": span,
                        "parent_node_type": type(p).__name__ if p is not None else "Module",
                        "total_source_loc": total_loc,
                        "mask_midpoint": mid,
                        "relative_position": round(rel, 6),
                        "mask_position_bin": bin_,
                        "all11_visible_after_mask_legacy": okL,
                        "all11_visible_after_mask_spec": okS,
                        "all11_visible_after_mask": preserves,
                        "first_blocking_category": (badL or badS) if not preserves else None,
                    })
                    total_candidates += 1
                    found += 1
                    node_dist[type(n).__name__] += 1
                    pos_dist[bin_] += 1
                    span_hist[span] += 1
                    preserve_dist["preserves_all11" if preserves else "breaks_all11"] += 1
                    if preserves:
                        found_preserving += 1

                if found:
                    programs_with_candidates += 1
                    per_prog_counts[min(found, 10)] += 1
                if found_preserving:
                    programs_with_preserving += 1
        checks = out.checks

    rep = {
        "stage": 5,
        "mask_rule": f"complete ast.If/ast.For/ast.While with {MASK_MIN} <= "
                     f"end_lineno - lineno + 1 <= {MASK_MAX}",
        "programs_in": total_programs,
        "programs_with_at_least_one_candidate": programs_with_candidates,
        "programs_with_at_least_one_category_preserving_candidate": programs_with_preserving,
        "total_candidates": total_candidates,
        "node_type_distribution": dict(node_dist),
        "position_distribution": dict(pos_dist),
        "category_preservation": dict(preserve_dist),
        "blocking_category_when_broken": dict(blocking_cat.most_common()),
        "mask_line_count_histogram": {str(k): v for k, v in sorted(span_hist.items())},
        "candidates_per_program_capped_at_10": {str(k): v for k, v in sorted(per_prog_counts.items())},
        "elapsed_seconds": round(time.time() - start, 1),
        "integrity_checks": checks,
    }
    write_text_verified(REPORTS / "stage05_mask_candidate_report.json",
                        json.dumps(rep, indent=2) + "\n")
    print("\n[done]")
    print(json.dumps({k: v for k, v in rep.items() if k != "integrity_checks"}, indent=2))


if __name__ == "__main__":
    main()
