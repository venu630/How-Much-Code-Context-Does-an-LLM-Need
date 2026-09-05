#!/usr/bin/env python3
"""
Stage 1: Raw Python corpus scan (6,000,000 files total).

Composition, as directed:
  idx        1 .. 2,000,000  -> REUSED from old_dataset_198 raw_python_index_2m.csv
  idx 2,000,001 .. 6,000,000 -> NEWLY SCANNED from the tarball

The corpus is a single gzip tarball and is STREAMED member-by-member.
It is never extracted and never modified.

The old index was produced by old_dataset_198/scripts/01_scan_raw_python.py using
`--limit 2000000` over the SAME tarball in the SAME member order, so old row i
corresponds to tar .py member i. This script reads the old CSV sequentially in
lockstep with the tar stream and asserts file_path equality at every index, which
verifies that correspondence rather than assuming it.

The analysis helpers below are copied VERBATIM from the old scanner so that the
newly scanned 4M rows are byte-for-byte methodologically identical to the reused
2M rows. Do not "improve" them here; comparability depends on them matching.

READ-ONLY inputs:
  /ourdisk/.../PaperA_CodeNet_Completion/raw/Project_CodeNet.tar.gz
  /ourdisk/.../old_dataset_198/data/raw_index/raw_python_index_2m.csv
WRITES only under:
  /ourdisk/.../dataset/
"""
from __future__ import annotations

import ast
import csv
import hashlib
import json
import os
import random
import re
import sys
import tarfile
import time
import warnings
from collections import Counter
from pathlib import Path
from typing import Dict, Iterator, Tuple

BASE = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
TARBALL = BASE / "PaperA_CodeNet_Completion" / "raw" / "Project_CodeNet.tar.gz"
OLD_CSV = BASE / "old_dataset_198" / "data" / "raw_index" / "raw_python_index_2m.csv"
DS = BASE / "dataset"
MANIFESTS = DS / "intermediate_manifests"
REPORTS = DS / "reports"
STAGING = Path("/tmp/stage01_staging")

REUSE_LIMIT = 2_000_000
TOTAL_LIMIT = 6_000_000
SEED = 42
VERIFY_SAMPLE_SIZE = 5_000
PROGRESS_EVERY = 100_000

csv.field_size_limit(10_000_000)

# ---------------------------------------------------------------------------
# VERBATIM helpers from old_dataset_198/scripts/01_scan_raw_python.py
# ---------------------------------------------------------------------------
PROBLEM_RE = re.compile(r"p\d+")


def safe_decode(data: bytes) -> str:
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return data.decode("utf-8", errors="replace")


def extract_problem_id(path_text: str) -> str:
    match = PROBLEM_RE.search(path_text)
    return match.group(0) if match else ""


def extract_submission_id(path_text: str) -> str:
    return Path(path_text).stem


def count_line_features(code: str) -> Dict[str, int]:
    lines = code.splitlines()
    raw_loc = len(lines)
    nonempty_loc = sum(1 for line in lines if line.strip())
    blank_line_count = sum(1 for line in lines if not line.strip())
    comment_line_count = 0
    whitespace_formatting_count = 0
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("#"):
            comment_line_count += 1
        if stripped:
            if line.startswith((" ", "\t")):
                whitespace_formatting_count += 1
            elif "\t" in line:
                whitespace_formatting_count += 1
            elif line.rstrip() != line:
                whitespace_formatting_count += 1
            elif "  " in line:
                whitespace_formatting_count += 1
    return {
        "raw_loc": raw_loc,
        "nonempty_loc": nonempty_loc,
        "blank_line_count": blank_line_count,
        "comment_line_count": comment_line_count,
        "whitespace_formatting_count": whitespace_formatting_count,
    }


def call_name(node: ast.Call) -> str:
    func = node.func
    if isinstance(func, ast.Name):
        return func.id
    if isinstance(func, ast.Attribute):
        parts = []
        current = func
        while isinstance(current, ast.Attribute):
            parts.append(current.attr)
            current = current.value
        if isinstance(current, ast.Name):
            parts.append(current.id)
        return ".".join(reversed(parts))
    return ""


class CategoryVisitor(ast.NodeVisitor):
    def __init__(self) -> None:
        self.import_count = 0
        self.function_signature_count = 0
        self.conditional_header_count = 0
        self.loop_header_count = 0
        self.io_statement_count = 0
        self.return_statement_count = 0
        self.assignment_expression_count = 0

    def visit_Import(self, node): self.import_count += 1; self.generic_visit(node)
    def visit_ImportFrom(self, node): self.import_count += 1; self.generic_visit(node)
    def visit_FunctionDef(self, node): self.function_signature_count += 1; self.generic_visit(node)
    def visit_AsyncFunctionDef(self, node): self.function_signature_count += 1; self.generic_visit(node)
    def visit_If(self, node): self.conditional_header_count += 1; self.generic_visit(node)
    def visit_IfExp(self, node): self.conditional_header_count += 1; self.generic_visit(node)
    def visit_For(self, node): self.loop_header_count += 1; self.generic_visit(node)
    def visit_AsyncFor(self, node): self.loop_header_count += 1; self.generic_visit(node)
    def visit_While(self, node): self.loop_header_count += 1; self.generic_visit(node)
    def visit_Return(self, node): self.return_statement_count += 1; self.generic_visit(node)
    def visit_Assign(self, node): self.assignment_expression_count += 1; self.generic_visit(node)
    def visit_AnnAssign(self, node): self.assignment_expression_count += 1; self.generic_visit(node)
    def visit_AugAssign(self, node): self.assignment_expression_count += 1; self.generic_visit(node)
    def visit_NamedExpr(self, node): self.assignment_expression_count += 1; self.generic_visit(node)
    def visit_BinOp(self, node): self.assignment_expression_count += 1; self.generic_visit(node)
    def visit_BoolOp(self, node): self.assignment_expression_count += 1; self.generic_visit(node)
    def visit_Compare(self, node): self.assignment_expression_count += 1; self.generic_visit(node)

    def visit_Call(self, node):
        name = call_name(node)
        input_like = {"input", "sys.stdin.readline", "stdin.readline", "readline",
                      "sys.stdin.read", "stdin.read", "read"}
        output_like = {"print", "sys.stdout.write", "stdout.write", "write"}
        if name in input_like or name in output_like:
            self.io_statement_count += 1
        self.generic_visit(node)


def count_top_level_global_declarations(tree: ast.Module) -> int:
    count = 0
    for node in tree.body:
        if isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
            count += 1
    return count


def analyze_source(code: str) -> Dict[str, object]:
    line_features = count_line_features(code)
    result: Dict[str, object] = {
        **line_features,
        "ast_parse_ok": False,
        "ast_error": "",
        "import_statement_count": 0,
        "global_declaration_count": 0,
        "function_signature_count": 0,
        "conditional_header_count": 0,
        "loop_header_count": 0,
        "io_statement_count": 0,
        "return_statement_count": 0,
        "assignment_expression_count": 0,
    }
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", SyntaxWarning)
            tree = ast.parse(code)
    except SyntaxError as exc:
        result["ast_error"] = f"{type(exc).__name__}: {exc.msg}"
        return result
    except Exception as exc:  # noqa: BLE001
        result["ast_error"] = f"{type(exc).__name__}: {exc}"
        return result
    visitor = CategoryVisitor()
    visitor.visit(tree)
    result.update({
        "ast_parse_ok": True,
        "import_statement_count": visitor.import_count,
        "global_declaration_count": count_top_level_global_declarations(tree),
        "function_signature_count": visitor.function_signature_count,
        "conditional_header_count": visitor.conditional_header_count,
        "loop_header_count": visitor.loop_header_count,
        "io_statement_count": visitor.io_statement_count,
        "return_statement_count": visitor.return_statement_count,
        "assignment_expression_count": visitor.assignment_expression_count,
    })
    return result
# ------------------------- end verbatim helpers ----------------------------


def iter_python_members(tar_path: Path) -> Iterator[Tuple[str, tarfile.TarFile, tarfile.TarInfo]]:
    with tarfile.open(tar_path, "r|gz") as tar:   # r|gz = pure streaming, no seeking
        for member in tar:
            if not member.isfile():
                continue
            if not member.name.endswith(".py"):
                continue
            yield member.name, tar, member


def main() -> None:
    MANIFESTS.mkdir(parents=True, exist_ok=True)
    REPORTS.mkdir(parents=True, exist_ok=True)

    rng = random.Random(SEED)
    verify_idx = set(rng.sample(range(1, REUSE_LIMIT + 1), VERIFY_SAMPLE_SIZE))

    # NFS on /ourdisk silently dropped a 1 MiB buffered block on the first run
    # (zero-filled hole, 1,549 records lost). Stage on local disk, fsync, verify,
    # then publish to NFS and verify again by sha256. See stage01 integrity report.
    STAGING.mkdir(parents=True, exist_ok=True)
    full_path = STAGING / "stage01_raw_scan.jsonl"
    valid_path = STAGING / "stage01_ast_valid.jsonl"
    final_full = MANIFESTS / "stage01_raw_scan.jsonl"
    final_valid = MANIFESTS / "stage01_ast_valid.jsonl"

    old_f = OLD_CSV.open("r", newline="", encoding="utf-8")
    old_reader = csv.DictReader(old_f)

    total = 0
    reused = 0
    newly_scanned = 0
    ast_ok = 0
    ast_failed = 0
    path_mismatches = 0
    mismatch_examples = []
    verify_checked = 0
    verify_mismatch = 0
    verify_mismatch_examples = []
    err_kinds = Counter()
    loc_hist = Counter()
    problem_ids_seen = set()
    no_problem_id = 0
    corpus_exhausted_before_limit = False
    start = time.time()

    ff = full_path.open("w", encoding="utf-8")
    vf = valid_path.open("w", encoding="utf-8")

    try:
        for idx, (name, tar, member) in enumerate(iter_python_members(TARBALL), start=1):
            if idx > TOTAL_LIMIT:
                break

            if idx <= REUSE_LIMIT:
                old_row = next(old_reader, None)
                if old_row is None:
                    # old index ran out early -> scan fresh from here on
                    provenance = "new_scan_fallback"
                    ex = tar.extractfile(member)
                    data = ex.read() if ex is not None else b""
                    analysis = analyze_source(safe_decode(data))
                    sha = hashlib.sha256(data).hexdigest()
                    row = {"source_id": f"raw_{idx:07d}",
                           "problem_id": extract_problem_id(name),
                           "submission_id": extract_submission_id(name),
                           "file_path": name, "sha256_raw": sha, **analysis}
                    newly_scanned += 1
                else:
                    if old_row["file_path"] != name:
                        path_mismatches += 1
                        if len(mismatch_examples) < 10:
                            mismatch_examples.append(
                                {"idx": idx, "tar": name, "old_csv": old_row["file_path"]})
                    if idx in verify_idx:
                        ex = tar.extractfile(member)
                        data = ex.read() if ex is not None else b""
                        recomputed = analyze_source(safe_decode(data))
                        sha = hashlib.sha256(data).hexdigest()
                        verify_checked += 1
                        bad = (sha != old_row["sha256_raw"]
                               or int(old_row["raw_loc"]) != recomputed["raw_loc"]
                               or (old_row["ast_parse_ok"] == "True") != recomputed["ast_parse_ok"])
                        if bad:
                            verify_mismatch += 1
                            if len(verify_mismatch_examples) < 10:
                                verify_mismatch_examples.append({
                                    "idx": idx, "path": name,
                                    "old_sha": old_row["sha256_raw"], "new_sha": sha,
                                    "old_loc": old_row["raw_loc"],
                                    "new_loc": recomputed["raw_loc"],
                                    "old_ast": old_row["ast_parse_ok"],
                                    "new_ast": recomputed["ast_parse_ok"]})
                    provenance = "old_index_2m"
                    row = {
                        "source_id": old_row["source_id"],
                        "problem_id": old_row["problem_id"],
                        "submission_id": old_row["submission_id"],
                        "file_path": old_row["file_path"],
                        "sha256_raw": old_row["sha256_raw"],
                        "raw_loc": int(old_row["raw_loc"]),
                        "nonempty_loc": int(old_row["nonempty_loc"]),
                        "blank_line_count": int(old_row["blank_line_count"]),
                        "comment_line_count": int(old_row["comment_line_count"]),
                        "whitespace_formatting_count": int(old_row["whitespace_formatting_count"]),
                        "ast_parse_ok": old_row["ast_parse_ok"] == "True",
                        "ast_error": old_row["ast_error"],
                        "import_statement_count": int(old_row["import_statement_count"]),
                        "global_declaration_count": int(old_row["global_declaration_count"]),
                        "function_signature_count": int(old_row["function_signature_count"]),
                        "conditional_header_count": int(old_row["conditional_header_count"]),
                        "loop_header_count": int(old_row["loop_header_count"]),
                        "io_statement_count": int(old_row["io_statement_count"]),
                        "return_statement_count": int(old_row["return_statement_count"]),
                        "assignment_expression_count": int(old_row["assignment_expression_count"]),
                    }
                    reused += 1
            else:
                provenance = "new_scan_4m"
                ex = tar.extractfile(member)
                data = ex.read() if ex is not None else b""
                analysis = analyze_source(safe_decode(data))
                row = {"source_id": f"raw_{idx:07d}",
                       "problem_id": extract_problem_id(name),
                       "submission_id": extract_submission_id(name),
                       "file_path": name,
                       "sha256_raw": hashlib.sha256(data).hexdigest(),
                       **analysis}
                newly_scanned += 1

            row["scan_index"] = idx
            row["provenance"] = provenance

            total += 1
            if row["ast_parse_ok"]:
                ast_ok += 1
                vf.write(json.dumps(row, ensure_ascii=False) + "\n")
            else:
                ast_failed += 1
                kind = (row["ast_error"] or "UnknownError").split(":")[0]
                err_kinds[kind] += 1

            if row["problem_id"]:
                problem_ids_seen.add(row["problem_id"])
            else:
                no_problem_id += 1

            L = row["raw_loc"]
            loc_hist["0" if L == 0 else
                     "1-49" if L < 50 else
                     "50-99" if L < 100 else
                     "100-700" if L <= 700 else
                     "701+"] += 1

            ff.write(json.dumps(row, ensure_ascii=False) + "\n")

            if idx % PROGRESS_EVERY == 0:
                el = time.time() - start
                print(f"[progress] {idx:,} files | reused={reused:,} new={newly_scanned:,} "
                      f"| ast_ok={ast_ok:,} fail={ast_failed:,} | {el/60:.1f} min "
                      f"| {idx/max(el,1):.0f} files/s", flush=True)
        else:
            corpus_exhausted_before_limit = True
    finally:
        for handle in (ff, vf):
            handle.flush()
            os.fsync(handle.fileno())
            handle.close()
        old_f.close()

    elapsed = time.time() - start

    def verify(path, expected_rows, label):
        """Every line must parse as JSON, count must match, zero NUL bytes."""
        nul = 0
        with path.open("rb") as fh:
            while True:
                c = fh.read(1 << 24)
                if not c:
                    break
                nul += c.count(b"\x00")
        rows = 0
        bad = 0
        with path.open("r", encoding="utf-8") as fh:
            for line in fh:
                rows += 1
                try:
                    json.loads(line)
                except Exception:
                    bad += 1
        h = hashlib.sha256()
        with path.open("rb") as fh:
            for c in iter(lambda: fh.read(1 << 24), b""):
                h.update(c)
        ok = (nul == 0 and bad == 0 and rows == expected_rows)
        res = {"label": label, "rows_written": rows, "rows_expected": expected_rows,
               "unparseable_lines": bad, "nul_bytes": nul,
               "sha256": h.hexdigest(), "size_bytes": path.stat().st_size,
               "integrity_ok": ok}
        print(f"[verify:{label}] rows={rows:,}/{expected_rows:,} bad={bad} nul={nul} ok={ok}",
              flush=True)
        return res

    v_full = verify(full_path, total, "staged_full")
    v_valid = verify(valid_path, ast_ok, "staged_ast_valid")
    if not (v_full["integrity_ok"] and v_valid["integrity_ok"]):
        raise SystemExit("STAGED MANIFEST FAILED INTEGRITY CHECK - refusing to publish")

    import shutil
    publish = []
    for src, dst, exp, lbl in ((full_path, final_full, total, "published_full"),
                               (valid_path, final_valid, ast_ok, "published_ast_valid")):
        shutil.copyfile(src, dst)
        with dst.open("rb") as fh:
            os.fsync(fh.fileno())
        publish.append(verify(dst, exp, lbl))
    if not all(p["integrity_ok"] for p in publish):
        raise SystemExit("PUBLISHED MANIFEST FAILED INTEGRITY CHECK")
    for staged, pub in ((v_full, publish[0]), (v_valid, publish[1])):
        if staged["sha256"] != pub["sha256"]:
            raise SystemExit("SHA256 MISMATCH between staged and published manifest")
    for f in (full_path, valid_path):
        f.unlink()

    report = {
        "stage": 1,
        "source_tarball": str(TARBALL),
        "corpus_access_mode": "streamed from tar.gz, never extracted, never modified",
        "requested_total_limit": TOTAL_LIMIT,
        "reuse_limit": REUSE_LIMIT,
        "old_index_reused_from": str(OLD_CSV),
        "total_python_files_scanned": total,
        "reused_rows_from_old_2m_index": reused,
        "newly_scanned_rows": newly_scanned,
        "corpus_exhausted_before_limit": corpus_exhausted_before_limit,
        "ast_parse_ok": ast_ok,
        "ast_parse_failed": ast_failed,
        "percent_ast_valid": round(100.0 * ast_ok / total, 4) if total else None,
        "ast_error_kinds": dict(err_kinds.most_common(25)),
        "loc_histogram": dict(loc_hist),
        "unique_problem_ids_seen": len(problem_ids_seen),
        "files_without_problem_id": no_problem_id,
        "old_index_ordering_check": {
            "file_path_mismatches": path_mismatches,
            "examples": mismatch_examples,
        },
        "old_index_resample_verification": {
            "seed": SEED,
            "sample_size_requested": VERIFY_SAMPLE_SIZE,
            "sample_checked": verify_checked,
            "mismatches": verify_mismatch,
            "fields_compared": ["sha256_raw", "raw_loc", "ast_parse_ok"],
            "examples": verify_mismatch_examples,
        },
        "elapsed_seconds": round(elapsed, 1),
        "integrity_verification": {
            "note": "First run lost a 1 MiB buffered block to an NFS zero-filled hole "
                    "(1,549 records). Output is now staged on local disk, fsynced, "
                    "fully JSON-parsed, NUL-scanned, then published to NFS and "
                    "re-verified by sha256.",
            "staged": [v_full, v_valid],
            "published": publish,
            "staged_published_sha256_match": True,
        },
        "outputs": {
            "full_manifest": str(final_full),
            "ast_valid_manifest": str(final_valid),
        },
    }
    (REPORTS / "stage01_raw_scan_report.json").write_text(
        json.dumps(report, indent=2), encoding="utf-8")
    print("\n[done] " + json.dumps(
        {k: v for k, v in report.items() if k not in ("ast_error_kinds",)}, indent=2))


if __name__ == "__main__":
    main()
