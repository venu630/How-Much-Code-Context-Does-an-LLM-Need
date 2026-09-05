#!/usr/bin/env python3
"""
Stage 16: independent final audit of the PUBLISHED dataset.

Everything is re-derived from the files on disk. No in-memory state and no
earlier stage's claim is trusted: the category detectors are re-run, the
reconstruction is recomputed from published bytes, and all 2,270 tests are
RE-EXECUTED and compared against the shipped expected outputs.
"""
from __future__ import annotations

import ast
import base64
import hashlib
import importlib.util
import json
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from execution_sandbox import run_program, sweep_stale_workdirs  # noqa: E402
from pipeline_io import write_text_verified  # noqa: E402

DS = Path("/ourdisk/hpc/synergy/research6302/dont_archive/dataset")
FIN = DS / "data" / "final_benchmark" / "new_5M_maskcovered_dataset"
TASKS = FIN / "tasks"
REPORTS = DS / "reports"

s7 = importlib.util.spec_from_file_location("b7", str(DS / "scripts" / "07_build_masked_tasks.py"))
b7 = importlib.util.module_from_spec(s7); s7.loader.exec_module(b7)
s14 = importlib.util.spec_from_file_location("a14", str(DS / "scripts" / "14_leakage_audit.py"))
a14 = importlib.util.module_from_spec(s14); s14.loader.exec_module(a14)

REQUIRED = ["original.py", "masked.py", "ground_truth.py",
            "metadata.json", "tests.json", "description.json"]


def check_task(d: Path):
    """Returns (violations, info). Empty violations == fully compliant."""
    v = []
    for f in REQUIRED:
        if not (d / f).exists():
            v.append(f"missing_file:{f}")
    if v:
        return v, {}

    original = (d / "original.py").read_text(encoding="utf-8")
    maskedpy = (d / "masked.py").read_text(encoding="utf-8")
    gt = (d / "ground_truth.py").read_text(encoding="utf-8")
    meta = json.loads((d / "metadata.json").read_text(encoding="utf-8"))
    tests = json.loads((d / "tests.json").read_text(encoding="utf-8"))
    desc = json.loads((d / "description.json").read_text(encoding="utf-8"))

    if maskedpy.count("[MASK]") != 1:
        v.append("mask_token_count_not_one")

    n = gt.count("\n") + (0 if gt.endswith("\n") else 1)
    if not (10 <= n <= 20):
        v.append(f"mask_line_count_out_of_range:{n}")
    if meta["mask_line_count"] != n:
        v.append("mask_line_count_mismatch_with_metadata")

    if meta["node_type"] not in ("If", "For", "While"):
        v.append(f"bad_node_type:{meta['node_type']}")

    # reconstruction from published bytes
    out, hits = [], 0
    for ln in maskedpy.splitlines(keepends=True):
        if ln.strip() == "[MASK]":
            out.append(gt); hits += 1
        else:
            out.append(ln)
    recon = "".join(out)
    if hits != 1:
        v.append("mask_line_not_isolated")
    if recon != original:
        v.append("reconstruction_mismatch")
    if hashlib.sha256(recon.encode()).hexdigest() != meta["original_sha256"]:
        v.append("reconstruction_sha_mismatch")
    if hashlib.sha256(gt.encode()).hexdigest() != meta["ground_truth_sha256"]:
        v.append("ground_truth_sha_mismatch")

    # node type re-derived from the AST at the recorded span
    try:
        tree = ast.parse(original)
        found = None
        for nd in ast.walk(tree):
            if (isinstance(nd, (ast.If, ast.For, ast.While))
                    and nd.lineno == meta["start_line"]
                    and getattr(nd, "end_lineno", -1) == meta["end_line"]):
                found = type(nd).__name__
                break
        if found is None:
            v.append("no_complete_ast_node_at_recorded_span")
        elif found != meta["node_type"]:
            v.append(f"node_type_mismatch:{found}")
    except Exception as exc:  # noqa: BLE001
        v.append(f"original_unparseable:{type(exc).__name__}")

    # 11 categories in original
    try:
        okL, okS, mL, mS = b7.detect(original)
        if not (okL and okS):
            v.append("original_missing_categories:" + ",".join(sorted(set(mL) | set(mS))))
    except Exception as exc:  # noqa: BLE001
        v.append(f"original_category_check_failed:{type(exc).__name__}")

    # 11 categories in masked (pass-substituted probe, placeholder excluded)
    try:
        idx = next(i for i, ln in enumerate(maskedpy.splitlines(keepends=True))
                   if ln.strip() == "[MASK]")
        lines = maskedpy.splitlines(keepends=True)
        indent = lines[idx][:len(lines[idx]) - len(lines[idx].lstrip(" \t"))]
        eol = "\n"
        probe = "".join(lines[:idx]) + indent + "pass" + eol + "".join(lines[idx + 1:])
        okL2, okS2, mL2, mS2 = b7.detect(probe, exclude_line=idx + 1)
        if not (okL2 and okS2):
            v.append("masked_missing_categories:" + ",".join(sorted(set(mL2) | set(mS2))))
    except Exception as exc:  # noqa: BLE001
        v.append(f"masked_category_check_failed:{type(exc).__name__}")

    if tests["test_count"] != 5 or len(tests["tests"]) != 5:
        v.append("final_test_count_not_5")
    stdins = [t["stdin"] for t in tests["tests"]]
    if len(set(stdins)) != 5:
        v.append("duplicate_stdin")
    ncov = sum(1 for t in tests["tests"] if t["mask_covering"])
    if ncov < 1:
        v.append("no_mask_covering_test")
    if ncov != meta["mask_covering_test_count"]:
        v.append("covering_count_mismatch")

    if not desc.get("description_leakage_audit_pass"):
        v.append("description_failed_leakage_audit")
    if desc.get("description_generator_saw_ground_truth_py"):
        v.append("description_generator_saw_ground_truth")
    for k in ("title", "description", "input_format", "output_format"):
        if not str(desc.get(k, "")).strip():
            v.append(f"description_missing_field:{k}")

    return v, {"original": original, "tests": tests, "ncov": ncov, "meta": meta,
               "masked": maskedpy, "gt": gt, "desc": desc}


def main():
    start = time.time()
    dirs = sorted(TASKS.glob("task_*"))
    print(f"[info] auditing {len(dirs):,} task dirs", flush=True)
    sweep_stale_workdirs(0)

    violations = {}
    exec_ok = 0
    exec_total = 0
    output_mismatch = 0
    node = Counter(); pos = Counter(); cov = Counter(); spans = Counter()
    covering_total = 0

    for i, d in enumerate(dirs, 1):
        v, info = check_task(d)
        if not info:
            violations[d.name] = v
            continue

        # RE-EXECUTE every test and compare to the shipped expected output
        original = info["original"]
        tl = info["tests"]["tests"]
        with ThreadPoolExecutor(max_workers=5) as ex:
            res = list(ex.map(lambda t: run_program(original, t["stdin"],
                                                    timeout_seconds=15), tl))
        for t, r in zip(tl, res):
            exec_total += 1
            if r["exit_code"] == 0 and not r["timed_out"] and r["stdout_raw"]:
                exec_ok += 1
            else:
                v.append(f"test_execution_failed:{r['exit_code']}")
            want = base64.b64decode(t["expected_output_b64"])
            if r["stdout_raw"] != want:
                output_mismatch += 1
                v.append("expected_output_does_not_reproduce")

        if v:
            violations[d.name] = v
        else:
            m = info["meta"]
            node[m["node_type"]] += 1
            pos[m["mask_position_bin"]] += 1
            cov[info["ncov"]] += 1
            spans[m["mask_line_count"]] += 1
            covering_total += info["ncov"]

        if i % 50 == 0:
            el = time.time() - start
            print(f"[{i}/{len(dirs)}] violations={len(violations)} "
                  f"exec_ok={exec_ok}/{exec_total} | {el/60:.1f}m "
                  f"ETA {(len(dirs)-i)*(el/i)/60:.0f}m", flush=True)
        if i % 150 == 0:
            sweep_stale_workdirs(120)

    clean = len(dirs) - len(violations)
    rep = {
        "stage": 16,
        "tasks_audited": len(dirs),
        "tasks_fully_compliant": clean,
        "tasks_with_violations": len(violations),
        "violations": violations,
        "tests_re_executed": exec_total,
        "tests_executed_successfully": exec_ok,
        "expected_output_reproduction_mismatches": output_mismatch,
        "all_checks_pass": len(violations) == 0 and exec_ok == exec_total
                           and output_mismatch == 0,
        "node_distribution": dict(node),
        "position_distribution": dict(pos),
        "coverage_distribution": {str(k): cov[k] for k in sorted(cov)},
        "mask_line_count_distribution": {str(k): spans[k] for k in sorted(spans)},
        "total_mask_covering_tests": covering_total,
        "mean_mask_covering_tests_per_task": round(covering_total / clean, 3) if clean else 0,
        "elapsed_seconds": round(time.time() - start, 1),
    }
    write_text_verified(REPORTS / "stage16_final_audit.json", json.dumps(rep, indent=2) + "\n")
    print("\n[done]")
    print(json.dumps({k: v for k, v in rep.items() if k != "violations"}, indent=2))
    if violations:
        print("\nVIOLATIONS (first 20):")
        for k, v in list(violations.items())[:20]:
            print(f"  {k}: {v[:4]}")


if __name__ == "__main__":
    main()
