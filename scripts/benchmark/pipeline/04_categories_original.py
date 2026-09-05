#!/usr/bin/env python3
"""
Stage 4: 11-category requirement applied to original.py candidates.

Two detector variants are computed for EVERY program:

  LEGACY : the exact definitions used by the previous 198-task dataset
           (old_dataset_198/scripts/06_strict_category_audit.py), reused verbatim
           so the new benchmark stays methodologically comparable.

  SPEC   : the definitions written in the current project brief, which differ from
           LEGACY in four places:
             function_class_signatures  - SPEC also counts ClassDef
             return_control_transfer    - SPEC also counts Break/Continue/Raise and
                                          exit()/quit()/sys.exit()
             conditional_headers        - SPEC is statement-level if/elif/else;
                                          LEGACY additionally counts IfExp ternaries
             whitespace_formatting      - SPEC requires genuine block indentation;
                                          LEGACY accepts any indent/tab/trailing
                                          space/double space, which would let a
                                          completely flat script pass

Both results are recorded per program so the filtering decision is auditable and
the effect of the difference is measured rather than assumed.

This stage also caches the source text of every candidate into the NEW workspace
so later stages do not have to re-stream the tarball. Each cached source is
verified against the sha256 recorded in Stage 1.

READ-ONLY: the corpus tarball. WRITES: only under dataset/.
"""
from __future__ import annotations

import ast
import io
import json
import sys
import tarfile
import time
import tokenize
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pipeline_io import VerifiedJsonlWriter, write_text_verified  # noqa: E402

import hashlib

BASE = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
TARBALL = BASE / "PaperA_CodeNet_Completion" / "raw" / "Project_CodeNet.tar.gz"
DS = BASE / "dataset"
MAN = DS / "intermediate_manifests"
REPORTS = DS / "reports"
FIN = DS / "data" / "final_benchmark" / "new_5M_maskcovered_dataset"

IN_PATH = MAN / "stage02_loc_filtered.jsonl"
OUT_PASS = MAN / "stage04_all11_original.jsonl"
OUT_AUDIT = MAN / "stage04_category_audit_all.jsonl"
OUT_SOURCES = DS / "data" / "source_cache" / "stage04_sources.jsonl"

CATS = [
    "import_statements",
    "global_declarations",
    "function_class_signatures",
    "conditional_headers",
    "loop_headers",
    "io_statements",
    "return_control_transfer",
    "assignment_expression_operations",
    "comments",
    "blank_lines",
    "whitespace_formatting",
]

INPUT_LIKE = {"input", "sys.stdin.readline", "stdin.readline", "readline",
              "sys.stdin.read", "stdin.read", "read"}
OUTPUT_LIKE = {"print", "sys.stdout.write", "stdout.write", "write"}
EXIT_LIKE = {"exit", "quit", "sys.exit", "os._exit"}


def call_name(node: ast.Call) -> str:
    func = node.func
    if isinstance(func, ast.Name):
        return func.id
    if isinstance(func, ast.Attribute):
        parts = []
        cur = func
        while isinstance(cur, ast.Attribute):
            parts.append(cur.attr)
            cur = cur.value
        if isinstance(cur, ast.Name):
            parts.append(cur.id)
        return ".".join(reversed(parts))
    return ""


class Detector(ast.NodeVisitor):
    """Collects both LEGACY and SPEC evidence in a single AST walk."""

    def __init__(self, tree: ast.Module):
        self.c = Counter()
        self._top = {id(n) for n in tree.body}

    # --- imports (identical in both) ---
    def visit_Import(self, n): self.c["import"] += 1; self.generic_visit(n)
    def visit_ImportFrom(self, n): self.c["import"] += 1; self.generic_visit(n)

    # --- function / class signatures ---
    def visit_FunctionDef(self, n): self.c["func"] += 1; self.generic_visit(n)
    def visit_AsyncFunctionDef(self, n): self.c["func"] += 1; self.generic_visit(n)
    def visit_ClassDef(self, n): self.c["class"] += 1; self.generic_visit(n)

    # --- conditionals ---
    def visit_If(self, n):
        self.c["if_stmt"] += 1
        if n.orelse:
            self.c["if_has_else_or_elif"] += 1
        self.generic_visit(n)

    def visit_IfExp(self, n): self.c["ifexp"] += 1; self.generic_visit(n)

    # --- loops ---
    def visit_For(self, n): self.c["loop"] += 1; self.generic_visit(n)
    def visit_AsyncFor(self, n): self.c["loop"] += 1; self.generic_visit(n)
    def visit_While(self, n): self.c["loop"] += 1; self.generic_visit(n)

    # --- control transfer ---
    def visit_Return(self, n): self.c["return"] += 1; self.generic_visit(n)
    def visit_Break(self, n): self.c["break"] += 1; self.generic_visit(n)
    def visit_Continue(self, n): self.c["continue"] += 1; self.generic_visit(n)
    def visit_Raise(self, n): self.c["raise"] += 1; self.generic_visit(n)

    # --- assignment / expression ---
    def visit_Assign(self, n):
        if id(n) in self._top:
            self.c["global"] += 1
        self.c["assign"] += 1
        self.generic_visit(n)

    def visit_AnnAssign(self, n):
        if id(n) in self._top:
            self.c["global"] += 1
        self.c["assign"] += 1
        self.generic_visit(n)

    def visit_AugAssign(self, n):
        if id(n) in self._top:
            self.c["global"] += 1
        self.c["assign"] += 1
        self.generic_visit(n)

    def visit_NamedExpr(self, n): self.c["assign"] += 1; self.generic_visit(n)
    def visit_BinOp(self, n): self.c["assign"] += 1; self.generic_visit(n)
    def visit_BoolOp(self, n): self.c["assign"] += 1; self.generic_visit(n)
    def visit_Compare(self, n): self.c["assign"] += 1; self.generic_visit(n)

    def visit_Call(self, n):
        name = call_name(n)
        if name in INPUT_LIKE or name in OUTPUT_LIKE:
            self.c["io"] += 1
        if name in EXIT_LIKE:
            self.c["exitcall"] += 1
        self.generic_visit(n)


def line_level(code: str) -> dict:
    """Comments via tokenize; blank lines and both whitespace variants via source."""
    comments = 0
    try:
        for tok in tokenize.generate_tokens(io.StringIO(code).readline):
            if tok.type == tokenize.COMMENT:
                comments += 1
    except (tokenize.TokenError, IndentationError):
        comments = sum(1 for ln in code.splitlines() if ln.strip().startswith("#"))

    blanks = 0
    ws_legacy = 0
    indented = 0
    for line in code.splitlines():
        stripped = line.strip()
        if not stripped:
            blanks += 1
            continue
        if (line.startswith((" ", "\t")) or "\t" in line
                or line.rstrip() != line or "  " in line):
            ws_legacy += 1
        if line.startswith((" ", "\t")):
            indented += 1
    return {"comments": comments, "blanks": blanks,
            "ws_legacy": ws_legacy, "indented_lines": indented}


def has_block_indentation(tree: ast.Module) -> bool:
    """SPEC whitespace_formatting: a real Python block body, indented under a header.

    Requires a compound-statement body whose first statement starts on a later
    line at a greater column than its header. This is true block structure, not
    incidental spacing, so a completely flat script cannot satisfy it.
    """
    for node in ast.walk(tree):
        body = getattr(node, "body", None)
        if not isinstance(body, list) or not body:
            continue
        if not isinstance(node, (ast.If, ast.For, ast.AsyncFor, ast.While,
                                 ast.FunctionDef, ast.AsyncFunctionDef,
                                 ast.ClassDef, ast.With, ast.AsyncWith,
                                 ast.Try, ast.ExceptHandler)):
            continue
        head = getattr(node, "lineno", None)
        first = body[0]
        if head is None or not hasattr(first, "lineno"):
            continue
        if first.lineno > head and getattr(first, "col_offset", 0) > getattr(node, "col_offset", 0):
            return True
        for attr in ("orelse", "finalbody"):
            alt = getattr(node, attr, None)
            if alt and hasattr(alt[0], "lineno") and hasattr(alt[0], "col_offset"):
                if alt[0].col_offset > getattr(node, "col_offset", 0):
                    return True
    return False


def analyze(code: str) -> dict:
    try:
        tree = ast.parse(code)
    except Exception as exc:  # noqa: BLE001
        return {"parse_ok": False, "parse_error": f"{type(exc).__name__}: {exc}"}

    d = Detector(tree)
    d.visit(tree)
    c = d.c
    ll = line_level(code)

    legacy = {
        "import_statements": c["import"],
        "global_declarations": c["global"],
        "function_class_signatures": c["func"],                       # no ClassDef
        "conditional_headers": c["if_stmt"] + c["ifexp"],             # incl. ternaries
        "loop_headers": c["loop"],
        "io_statements": c["io"],
        "return_control_transfer": c["return"],                       # Return only
        "assignment_expression_operations": c["assign"],
        "comments": ll["comments"],
        "blank_lines": ll["blanks"],
        "whitespace_formatting": ll["ws_legacy"],                     # loose
    }
    spec = {
        "import_statements": c["import"],
        "global_declarations": c["global"],
        "function_class_signatures": c["func"] + c["class"],
        "conditional_headers": c["if_stmt"],
        "loop_headers": c["loop"],
        "io_statements": c["io"],
        "return_control_transfer": (c["return"] + c["break"] + c["continue"]
                                    + c["raise"] + c["exitcall"]),
        "assignment_expression_operations": c["assign"],
        "comments": ll["comments"],
        "blank_lines": ll["blanks"],
        "whitespace_formatting": 1 if has_block_indentation(tree) else 0,
    }
    return {
        "parse_ok": True,
        "parse_error": "",
        "legacy_counts": legacy,
        "spec_counts": spec,
        "legacy_missing": [k for k in CATS if legacy[k] <= 0],
        "spec_missing": [k for k in CATS if spec[k] <= 0],
        "legacy_pass": all(legacy[k] > 0 for k in CATS),
        "spec_pass": all(spec[k] > 0 for k in CATS),
        "indented_line_count": ll["indented_lines"],
    }


def main() -> None:
    start = time.time()
    wanted = {}
    with IN_PATH.open(encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            wanted[r["file_path"]] = r
    print(f"[info] targets: {len(wanted):,}", flush=True)

    found = 0
    sha_mismatch = 0
    legacy_pass = 0
    spec_pass = 0
    both_pass = 0
    legacy_fail_counts = Counter()
    spec_fail_counts = Counter()
    legacy_missing_combos = Counter()
    disagree = Counter()
    seen_scanned = 0

    src_writer = VerifiedJsonlWriter(OUT_SOURCES, "stage04_sources")
    audit_writer = VerifiedJsonlWriter(OUT_AUDIT, "stage04_category_audit_all")
    pass_writer = VerifiedJsonlWriter(OUT_PASS, "stage04_all11_original")

    with src_writer as sw, audit_writer as aw, pass_writer as pw:
        with tarfile.open(TARBALL, "r|gz") as tar:
            for member in tar:
                if not member.isfile() or not member.name.endswith(".py"):
                    continue
                seen_scanned += 1
                row = wanted.get(member.name)
                if row is None:
                    continue
                ex = tar.extractfile(member)
                data = ex.read() if ex is not None else b""
                sha = hashlib.sha256(data).hexdigest()
                if sha != row["sha256_raw"]:
                    sha_mismatch += 1
                    continue
                found += 1
                try:
                    code = data.decode("utf-8")
                except UnicodeDecodeError:
                    code = data.decode("utf-8", errors="replace")

                sw.write({"source_id": row["source_id"],
                          "problem_id": row["problem_id"],
                          "submission_id": row["submission_id"],
                          "file_path": member.name,
                          "sha256_raw": sha,
                          "raw_loc": row["raw_loc"],
                          "source_text": code})

                a = analyze(code)
                rec = {"source_id": row["source_id"],
                       "problem_id": row["problem_id"],
                       "submission_id": row["submission_id"],
                       "file_path": member.name,
                       "sha256_raw": sha,
                       "raw_loc": row["raw_loc"],
                       **a}
                aw.write(rec)

                if a.get("parse_ok"):
                    if a["legacy_pass"]:
                        legacy_pass += 1
                    else:
                        for m in a["legacy_missing"]:
                            legacy_fail_counts[m] += 1
                        legacy_missing_combos[", ".join(a["legacy_missing"])] += 1
                    if a["spec_pass"]:
                        spec_pass += 1
                    else:
                        for m in a["spec_missing"]:
                            spec_fail_counts[m] += 1
                    if a["legacy_pass"] and a["spec_pass"]:
                        both_pass += 1
                        pw.write({k: v for k, v in rec.items()
                                  if k not in ("legacy_missing", "spec_missing")})
                    if a["legacy_pass"] != a["spec_pass"]:
                        disagree["legacy_only" if a["legacy_pass"] else "spec_only"] += 1

                if found % 5000 == 0:
                    print(f"[progress] matched {found:,}/{len(wanted):,} "
                          f"({time.time()-start:.0f}s)", flush=True)

    checks = src_writer.checks + audit_writer.checks + pass_writer.checks
    report = {
        "stage": 4,
        "count_before_category_filter": len(wanted),
        "sources_recovered_from_tarball": found,
        "sha256_mismatches": sha_mismatch,
        "python_members_streamed": seen_scanned,
        "legacy_definition_pass_all11": legacy_pass,
        "spec_definition_pass_all11": spec_pass,
        "pass_under_BOTH_definitions": both_pass,
        "definitions_disagree": dict(disagree),
        "legacy_per_category_failures": dict(legacy_fail_counts.most_common()),
        "spec_per_category_failures": dict(spec_fail_counts.most_common()),
        "legacy_top_missing_combinations": dict(legacy_missing_combos.most_common(15)),
        "elapsed_seconds": round(time.time() - start, 1),
        "integrity_checks": checks,
    }
    write_text_verified(REPORTS / "stage04_category_report.json",
                        json.dumps(report, indent=2) + "\n")
    print("\n[done]")
    print(json.dumps({k: v for k, v in report.items()
                      if k != "integrity_checks"}, indent=2))


if __name__ == "__main__":
    main()
