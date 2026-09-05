#!/usr/bin/env python3
"""
Stage 12: regenerate fresh final expected outputs.

The 2,410 stdin inputs are frozen. Every expected output is now produced by
executing original.py from scratch in the Stage 8 sandbox.

NOTHING is reused: not the Stage 9 stdout, not the Stage 10/11 traced stdout, not
any cached result. Runs here are UNTRACED, so the recorded bytes are exactly what
a plain execution of original.py produces - tracing is an observer and its output
should not be what ships.

Per test the requirements are:
    exit code 0
    non-empty stdout
    3 fresh runs producing BYTE-IDENTICAL stdout (no normalization applied)
    the exact stdout bytes saved as the expected output

A task is dropped whole if any of its 5 tests fails. Partial tasks are never
emitted, because the benchmark requires exactly 5 tests.
"""
from __future__ import annotations

import base64
import hashlib
import json
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from execution_sandbox import run_program, sweep_stale_workdirs  # noqa: E402
from pipeline_io import VerifiedJsonlWriter, write_text_verified  # noqa: E402

DS = Path("/ourdisk/hpc/synergy/research6302/dont_archive/dataset")
MAN = DS / "intermediate_manifests"
REPORTS = DS / "reports"
FIN = DS / "data" / "final_benchmark" / "new_5M_maskcovered_dataset"

STABILITY_RUNS = 3
TIMEOUT = 15
WORKERS = 10


def run_one(args):
    original, stdin_text = args
    runs = [run_program(original, stdin_text, timeout_seconds=TIMEOUT)
            for _ in range(STABILITY_RUNS)]
    outs = [r["stdout_raw"] for r in runs]
    ok_exit = all(r["exit_code"] == 0 and not r["timed_out"] for r in runs)
    nonempty = len(outs[0]) > 0
    stable = len(set(outs)) == 1
    reason = None
    if any(r["timed_out"] for r in runs):
        reason = "timeout"
    elif not ok_exit:
        reason = "nonzero_exit"
    elif not nonempty:
        reason = "empty_stdout"
    elif not stable:
        reason = "unstable_output"
    return {"ok": ok_exit and nonempty and stable, "reason": reason,
            "stdout_bytes": outs[0],
            "exit_codes": [r["exit_code"] for r in runs],
            "truncated": runs[0]["stdout_truncated"]}


def main():
    start = time.time()
    src = {json.loads(l)["source_id"]: json.loads(l)
           for l in (MAN / "stage03_primary_sources.jsonl").open(encoding="utf-8")}
    tasks = [json.loads(l) for l in (MAN / "stage11_final_tests.jsonl").open(encoding="utf-8")]
    print(f"[info] tasks={len(tasks):,} tests={len(tasks)*5:,}", flush=True)
    sweep_stale_workdirs(0)

    kept = []
    drop = Counter()
    tests_run = 0
    tests_ok = 0
    regressions = []

    for i, t in enumerate(tasks, 1):
        s = src[t["source_id"]]
        original = s["original_py"]
        stdins = [x["stdin"] for x in t["tests"]]
        with ThreadPoolExecutor(max_workers=min(WORKERS, len(stdins))) as ex:
            res = list(ex.map(run_one, [(original, sd) for sd in stdins]))
        tests_run += len(res)
        tests_ok += sum(1 for r in res if r["ok"])
        if not all(r["ok"] for r in res):
            bad = [r["reason"] for r in res if not r["ok"]]
            drop[bad[0]] += 1
            regressions.append({"source_id": t["source_id"],
                                "problem_id": t["problem_id"],
                                "reasons": bad})
            continue
        out_tests = []
        for x, r in zip(t["tests"], res):
            b = r["stdout_bytes"]
            out_tests.append({
                "stdin": x["stdin"],
                "expected_output": b.decode("utf-8", errors="replace"),
                "expected_output_b64": base64.b64encode(b).decode("ascii"),
                "expected_output_sha256": hashlib.sha256(b).hexdigest(),
                "expected_output_bytes": len(b),
                "mask_covering": x["mask_covering"],
                "mask_body_lines_executed": x["mask_body_lines_executed"],
            })
        kept.append({**t, "tests": out_tests,
                     "all_tests_execute_successfully": True,
                     "expected_output_source": "fresh_execution_of_original_py_stage12"})
        if i % 50 == 0:
            el = time.time() - start
            print(f"[{i}/{len(tasks)}] kept={len(kept)} tests_ok={tests_ok}/{tests_run} "
                  f"| {el/60:.1f}m ETA {(len(tasks)-i)*(el/i)/60:.0f}m", flush=True)
        if i % 150 == 0:
            sweep_stale_workdirs(120)

    with VerifiedJsonlWriter(MAN / "stage12_final_outputs.jsonl", "stage12_final_outputs") as out:
        for k in kept:
            out.write(k)
        checks = out.checks

    n = len(kept)
    ident = sum(1 for k in kept
                if len({t["expected_output_sha256"] for t in k["tests"]}) == 1)
    rep = {
        "stage": 12,
        "tasks_in": len(tasks),
        "tasks_final": n,
        "tasks_dropped": len(tasks) - n,
        "drop_reasons": dict(drop),
        "regressions_detail": regressions[:40],
        "tests_executed": tests_run,
        "tests_successful": tests_ok,
        "expected_tests": n * 5,
        "all_tests_pass": tests_ok == tests_run and n == len(tasks),
        "stability_runs_per_test": STABILITY_RUNS,
        "expected_output_source": "fresh execution of original.py in Stage 12; "
                                  "no Stage 9/10/11 output reused; runs UNTRACED",
        "tasks_where_all_5_outputs_identical": ident,
        "total_mask_covering_tests": sum(t["mask_covering_test_count"] for t in kept),
        "elapsed_seconds": round(time.time() - start, 1),
        "integrity_checks": checks,
    }
    write_text_verified(REPORTS / "stage12_regeneration_report.json",
                        json.dumps(rep, indent=2) + "\n")
    print("\n[done]")
    print(json.dumps({k: v for k, v in rep.items()
                      if k not in ("integrity_checks", "regressions_detail")}, indent=2))


if __name__ == "__main__":
    main()
