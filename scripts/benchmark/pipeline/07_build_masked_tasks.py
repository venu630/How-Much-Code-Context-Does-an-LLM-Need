#!/usr/bin/env python3
"""
Stage 7: construct and validate masked tasks.

For each selected mask build original.py / masked.py / ground_truth.py, enforce the
exact reconstruction invariant, and re-audit the 11 categories on visible context.

masked.py
  The complete node span [start_line, end_line] is replaced by exactly one
  standalone [MASK], placed at the indentation the node began at (the leading
  whitespace of the node's first physical line).

ground_truth.py
  EXACTLY the removed source text, byte for byte: indentation, comments, blank
  lines, spacing and newlines preserved. Never reformatted. Never LLM-generated.

Reconstruction invariant
  Replacing the [MASK] line (including its line terminator) with ground_truth.py
  must reproduce original.py byte for byte. sha256 of the original, the ground
  truth and the reconstruction are all recorded. Failures are dropped.

Masked 11-category re-audit - INDEPENDENT METHOD
  Stage 5 predicted post-mask visibility by filtering original-source evidence
  line numbers against the masked span. Stage 7 deliberately re-derives the answer
  a different way: the span is replaced by a single `pass` line, producing a
  PARSEABLE document, and the full AST+tokenize detector is run on it. The
  placeholder's own line number is excluded from every evidence set so the
  placeholder cannot contribute to any category (this matters: an indented `pass`
  would otherwise supply whitespace-formatting evidence). The two methods are then
  compared; any disagreement is reported as a defect signal.
"""
from __future__ import annotations

import ast
import hashlib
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

IN_SEL = MAN / "stage06_selected_masks.jsonl"
IN_SRC = DS / "data" / "source_cache" / "stage04_sources.jsonl"
OUT = MAN / "stage07_masked_valid.jsonl"

MASK_TOKEN = "[MASK]"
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
            parts.append(cur.attr); cur = cur.value
        if isinstance(cur, ast.Name):
            parts.append(cur.id)
        return ".".join(reversed(parts))
    return ""


def detect(code, exclude_line=None):
    """Full AST+tokenize category detection. Returns (legacy_ok, spec_ok, missing)."""
    tree = ast.parse(code)
    L = defaultdict(set); S = defaultdict(set)
    top = {id(n) for n in tree.body}

    def add(d, cat, ln):
        if ln != exclude_line:
            d[cat].add(ln)

    for n in ast.walk(tree):
        ln = getattr(n, "lineno", None)
        if ln is None:
            continue
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            add(L, "import_statements", ln); add(S, "import_statements", ln)
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            add(L, "function_class_signatures", ln); add(S, "function_class_signatures", ln)
        elif isinstance(n, ast.ClassDef):
            add(S, "function_class_signatures", ln)
        elif isinstance(n, ast.If):
            add(L, "conditional_headers", ln); add(S, "conditional_headers", ln)
        elif isinstance(n, ast.IfExp):
            add(L, "conditional_headers", ln)
        elif isinstance(n, (ast.For, ast.AsyncFor, ast.While)):
            add(L, "loop_headers", ln); add(S, "loop_headers", ln)
        elif isinstance(n, ast.Return):
            add(L, "return_control_transfer", ln); add(S, "return_control_transfer", ln)
        elif isinstance(n, (ast.Break, ast.Continue, ast.Raise)):
            add(S, "return_control_transfer", ln)
        elif isinstance(n, ast.Call):
            nm = call_name(n)
            if nm in INPUT_LIKE or nm in OUTPUT_LIKE:
                add(L, "io_statements", ln); add(S, "io_statements", ln)
            if nm in EXIT_LIKE:
                add(S, "return_control_transfer", ln)
        if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
            add(L, "assignment_expression_operations", ln)
            add(S, "assignment_expression_operations", ln)
            if id(n) in top:
                add(L, "global_declarations", ln); add(S, "global_declarations", ln)
        elif isinstance(n, (ast.NamedExpr, ast.BinOp, ast.BoolOp, ast.Compare)):
            add(L, "assignment_expression_operations", ln)
            add(S, "assignment_expression_operations", ln)

    try:
        for tok in tokenize.generate_tokens(io.StringIO(code).readline):
            if tok.type == tokenize.COMMENT:
                add(L, "comments", tok.start[0]); add(S, "comments", tok.start[0])
    except (tokenize.TokenError, IndentationError):
        for i, ln_ in enumerate(code.splitlines(), 1):
            if ln_.strip().startswith("#"):
                add(L, "comments", i); add(S, "comments", i)

    for i, line in enumerate(code.splitlines(), 1):
        st = line.strip()
        if not st:
            add(L, "blank_lines", i); add(S, "blank_lines", i)
            continue
        if (line.startswith((" ", "\t")) or "\t" in line
                or line.rstrip() != line or "  " in line):
            add(L, "whitespace_formatting", i)

    ws = False
    for n in ast.walk(tree):
        if not isinstance(n, BLOCK_NODES):
            continue
        h = getattr(n, "lineno", None); hc = getattr(n, "col_offset", 0)
        if h is None or h == exclude_line:
            continue
        for attr in ("body", "orelse", "finalbody"):
            blk = getattr(n, attr, None)
            if not blk:
                continue
            b = blk[0]
            if (hasattr(b, "lineno") and hasattr(b, "col_offset")
                    and b.lineno != exclude_line
                    and b.lineno > h and b.col_offset > hc):
                ws = True
    if ws:
        S["whitespace_formatting"].add(-1)

    legacy_missing = [c for c in CATS if not L.get(c)]
    spec_missing = [c for c in CATS if not S.get(c)]
    return (not legacy_missing), (not spec_missing), legacy_missing, spec_missing


def main():
    start = time.time()
    sel = {}
    with IN_SEL.open(encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            sel[r["source_id"]] = r

    n_in = len(sel)
    built = 0
    dropped = Counter()
    recon_ok = 0
    recon_fail = 0
    reaudit_pass = 0
    reaudit_fail = 0
    per_cat_fail = Counter()
    disagreement = Counter()
    node_dist = Counter(); pos_dist = Counter()
    keyword_dist = Counter()

    with VerifiedJsonlWriter(OUT, "stage07_masked_valid") as out:
        with IN_SRC.open(encoding="utf-8") as f:
            for line in f:
                s = json.loads(line)
                r = sel.get(s["source_id"])
                if r is None:
                    continue
                code = s["source_text"]

                if MASK_TOKEN in code:
                    dropped["original_already_contains_MASK_token"] += 1
                    continue

                lines = code.splitlines(keepends=True)
                lo, hi = r["start_line"], r["end_line"]
                if lo < 1 or hi > len(lines) or lo > hi:
                    dropped["span_out_of_range"] += 1
                    continue

                ground_truth = "".join(lines[lo - 1:hi])
                if (hi - lo + 1) != r["mask_line_count"]:
                    dropped["mask_line_count_mismatch"] += 1
                    continue

                first = lines[lo - 1]
                indent = first[:len(first) - len(first.lstrip(" \t"))]
                stripped_head = first.strip()
                kw = stripped_head.split(" ")[0].split(":")[0]
                keyword_dist[kw] += 1
                body = first.rstrip("\r\n")
                eol = first[len(body):] or "\n"

                prefix = "".join(lines[:lo - 1])
                suffix = "".join(lines[hi:])
                mask_line = indent + MASK_TOKEN + eol
                masked = prefix + mask_line + suffix

                if masked.count(MASK_TOKEN) != 1:
                    dropped["mask_token_count_not_one"] += 1
                    continue

                reconstructed = prefix + ground_truth + suffix
                sha_o = hashlib.sha256(code.encode("utf-8")).hexdigest()
                sha_g = hashlib.sha256(ground_truth.encode("utf-8")).hexdigest()
                sha_r = hashlib.sha256(reconstructed.encode("utf-8")).hexdigest()
                exact = (reconstructed == code) and (sha_r == sha_o)
                if not exact:
                    recon_fail += 1
                    dropped["reconstruction_not_exact"] += 1
                    continue
                recon_ok += 1

                # independent re-audit on a parseable `pass`-substituted document
                probe = prefix + indent + "pass" + eol + suffix
                try:
                    okL, okS, missL, missS = detect(probe, exclude_line=lo)
                except Exception as exc:  # noqa: BLE001
                    dropped[f"reaudit_parse_error:{type(exc).__name__}"] += 1
                    continue

                passes = okL and okS
                predicted = r["all11_visible_after_mask"]
                if passes != predicted:
                    disagreement["stage5_pass_stage7_fail" if predicted
                                 else "stage5_fail_stage7_pass"] += 1
                if not passes:
                    reaudit_fail += 1
                    for c in set(missL) | set(missS):
                        per_cat_fail[c] += 1
                    dropped["masked_reaudit_failed"] += 1
                    continue
                reaudit_pass += 1

                built += 1
                node_dist[r["node_type"]] += 1
                pos_dist[r["mask_position_bin"]] += 1
                out.write({
                    "source_id": r["source_id"],
                    "problem_id": r["problem_id"],
                    "submission_id": r["submission_id"],
                    "source_file_path": r["source_file_path"],
                    "node_type": r["node_type"],
                    "start_line": lo,
                    "end_line": hi,
                    "mask_line_count": r["mask_line_count"],
                    "parent_node_type": r["parent_node_type"],
                    "total_source_loc": r["total_source_loc"],
                    "mask_midpoint": r["mask_midpoint"],
                    "relative_position": r["relative_position"],
                    "mask_position_bin": r["mask_position_bin"],
                    "mask_head_keyword": kw,
                    "mask_indent_repr": repr(indent),
                    "original_sha256": sha_o,
                    "ground_truth_sha256": sha_g,
                    "reconstructed_sha256": sha_r,
                    "reconstruction_success": True,
                    "masked_all11_legacy": okL,
                    "masked_all11_spec": okS,
                    "masked_all11": True,
                    "original_py": code,
                    "masked_py": masked,
                    "ground_truth_py": ground_truth,
                })
        checks = out.checks

    rep = {
        "stage": 7,
        "selected_masks_in": n_in,
        "tasks_constructed": built,
        "reconstruction_success": recon_ok,
        "reconstruction_failed": recon_fail,
        "tasks_before_masked_reaudit": recon_ok,
        "tasks_passing_masked_reaudit": reaudit_pass,
        "tasks_dropped_by_masked_reaudit": reaudit_fail,
        "per_category_failures_masked": dict(per_cat_fail.most_common()),
        "drop_reasons": dict(dropped.most_common()),
        "stage5_vs_stage7_disagreements": dict(disagreement),
        "node_distribution": dict(node_dist),
        "position_distribution": dict(pos_dist),
        "mask_head_keyword_distribution": dict(keyword_dist.most_common()),
        "unique_problems": None,
        "elapsed_seconds": round(time.time() - start, 1),
        "integrity_checks": checks,
    }
    write_text_verified(REPORTS / "stage07_construction_report.json",
                        json.dumps(rep, indent=2) + "\n")
    print("\n[done]")
    print(json.dumps({k: v for k, v in rep.items() if k != "integrity_checks"}, indent=2))


if __name__ == "__main__":
    main()
