#!/usr/bin/env python3
"""
Stage 10: mask coverage validation.

A test counts as MASK-COVERING only when execution reaches an executable
statement BELONGING TO the masked node's body, i.e. an executed line in
(start_line, end_line].

Why the header alone does not count
-----------------------------------
For an If node, executing start_line only means the condition was EVALUATED. If
the branch is not taken, nothing inside the removed region ran, and the test
tells us nothing about the hidden completion. For For/While, requiring a body
line means the loop genuinely entered at least one iteration rather than merely
evaluating its condition and falling through.

Both signals are recorded per test - strict body coverage and header-only - so
the difference between the rules is measured rather than asserted.

Executed line sets are persisted so every coverage decision can be audited.
"""
from __future__ import annotations

import json
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from execution_sandbox import run_traced, sweep_stale_workdirs  # noqa: E402
from pipeline_io import VerifiedJsonlWriter, write_text_verified  # noqa: E402

DS = Path("/ourdisk/hpc/synergy/research6302/dont_archive/dataset")
MAN = DS / "intermediate_manifests"
REPORTS = DS / "reports"
FIN = DS / "data" / "final_benchmark" / "new_5M_maskcovered_dataset"

TRACE_TIMEOUT = 30
WORKERS = 16


def main():
    start = time.time()
    src = {json.loads(l)["source_id"]: json.loads(l)
           for l in (MAN / "stage03_primary_sources.jsonl").open(encoding="utf-8")}
    tasks = [json.loads(l) for l in
             (MAN / "stage09_test_candidates_full.jsonl").open(encoding="utf-8")
             if json.loads(l)["has_five"]]
    print(f"[info] tasks with 5 valid tests: {len(tasks):,}", flush=True)
    sweep_stale_workdirs(0)

    cov_hist = Counter()
    lax_hist = Counter()
    trace_fail = 0
    total_tests = 0
    covering_total = 0
    node_cov = Counter()
    diff_tasks = 0

    def do_test(args):
        original, stdin_text = args
        return run_traced(original, stdin_text, timeout_seconds=TRACE_TIMEOUT)

    with VerifiedJsonlWriter(MAN / "stage10_test_coverage.jsonl",
                             "stage10_test_coverage") as out:
        for i, t in enumerate(tasks, 1):
            s = src[t["source_id"]]
            original = s["original_py"]
            lo, hi = s["start_line"], s["end_line"]
            stdins = [x["stdin"] for x in t["tests"]]

            with ThreadPoolExecutor(max_workers=min(WORKERS, len(stdins))) as ex:
                results = list(ex.map(do_test, [(original, sd) for sd in stdins]))

            tests = []
            n_cov = n_lax = 0
            for sd, r in zip(stdins, results):
                lines = set(r["executed_lines"])
                body = sorted(x for x in lines if lo < x <= hi)
                header = lo in lines
                covering = len(body) > 0
                if not r["trace_ok"]:
                    trace_fail += 1
                if covering:
                    n_cov += 1
                if covering or header:
                    n_lax += 1
                tests.append({
                    "stdin": sd,
                    "mask_covering": covering,
                    "header_executed": header,
                    "mask_body_lines_executed": body,
                    "mask_body_line_count": len(body),
                    "total_lines_executed": len(lines),
                    "trace_ok": r["trace_ok"],
                    "program_error": r["program_error"],
                    "executed_lines": sorted(lines),
                })
            total_tests += len(tests)
            covering_total += n_cov
            cov_hist[n_cov] += 1
            lax_hist[n_lax] += 1
            if n_cov == 0 and n_lax > 0:
                diff_tasks += 1
            if n_cov > 0:
                node_cov[s["node_type"]] += 1

            out.write({
                "source_id": t["source_id"], "problem_id": t["problem_id"],
                "node_type": s["node_type"], "start_line": lo, "end_line": hi,
                "mask_line_count": s["mask_line_count"],
                "mask_position_bin": s["mask_position_bin"],
                "final_test_count": len(tests),
                "mask_covering_test_count": n_cov,
                "mask_covering_test_count_lax_header_rule": n_lax,
                "passes_coverage_requirement": n_cov >= 1,
                "tests": tests,
            })
            if i % 50 == 0:
                el = time.time() - start
                print(f"[{i}/{len(tasks)}] covering>=1: "
                      f"{sum(v for k,v in cov_hist.items() if k>=1):,} "
                      f"| {el/60:.1f}m ETA {(len(tasks)-i)*(el/i)/60:.0f}m", flush=True)
            if i % 200 == 0:
                sweep_stale_workdirs(120)
        checks = out.checks

    passing = sum(v for k, v in cov_hist.items() if k >= 1)
    rep = {
        "stage": 10,
        "coverage_rule": "a test is mask-covering iff it executes at least one line "
                         "in (start_line, end_line]; executing the header line alone "
                         "does NOT count",
        "tracer": "sys.monitoring (PEP 669) LINE events, DISABLE after first hit",
        "tasks_in": len(tasks),
        "tests_traced": total_tests,
        "trace_failures": trace_fail,
        "tasks_with_at_least_one_covering_test": passing,
        "tasks_with_zero_covering_tests": len(tasks) - passing,
        "total_covering_tests": covering_total,
        "mean_covering_tests_per_task": round(covering_total / len(tasks), 3) if tasks else 0,
        "coverage_distribution_strict": {str(k): cov_hist[k] for k in sorted(cov_hist)},
        "coverage_distribution_lax_header_rule": {str(k): lax_hist[k] for k in sorted(lax_hist)},
        "tasks_saved_only_by_lax_rule": diff_tasks,
        "node_type_of_passing_tasks": dict(node_cov),
        "trace_timeout_seconds": TRACE_TIMEOUT,
        "elapsed_seconds": round(time.time() - start, 1),
        "integrity_checks": checks,
    }
    write_text_verified(REPORTS / "stage10_coverage_report.json",
                        json.dumps(rep, indent=2) + "\n")
    print("\n[done]")
    print(json.dumps({k: v for k, v in rep.items() if k != "integrity_checks"}, indent=2))


if __name__ == "__main__":
    main()
