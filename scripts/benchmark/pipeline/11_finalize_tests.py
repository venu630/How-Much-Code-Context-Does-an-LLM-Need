#!/usr/bin/env python3
"""
Stage 11: drop mask-blind tasks and finalise the test set.

Sources:
  stage10_test_coverage.jsonl   - 971 tasks traced; keep those with >=1 covering test
  stage10b_recovered.jsonl      - tasks rescued by coverage-guided regeneration

Every surviving task must have exactly 5 valid tests with at least 1 mask-covering.

Rescued tasks get their FULL 5-test set re-traced here. In Stage 10b only the
covering candidates received the 3-run stability confirmation; filler tests taken
from the earlier valid pool were traced but not re-confirmed. Re-tracing all five
gives every task an identically-derived coverage record, so no task enters the
benchmark on weaker evidence than another.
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
TIMEOUT = 20


def main():
    start = time.time()
    src = {json.loads(l)["source_id"]: json.loads(l)
           for l in (MAN / "stage03_primary_sources.jsonl").open(encoding="utf-8")}
    cov = [json.loads(l) for l in (MAN / "stage10_test_coverage.jsonl").open(encoding="utf-8")]
    rec_path = MAN / "stage10b_recovered.jsonl"
    rec = [json.loads(l) for l in rec_path.open(encoding="utf-8")] if rec_path.exists() else []

    before = len(cov)
    keep_direct = [c for c in cov if c["mask_covering_test_count"] >= 1]
    rescued = [r for r in rec if r.get("rescued")]
    dropped_zero = before - len(keep_direct) - len(rescued)

    print(f"[info] stage10 tasks={before:,} passing={len(keep_direct):,} "
          f"rescued={len(rescued):,}", flush=True)
    sweep_stale_workdirs(0)

    final = []
    drop = Counter()
    cov_hist = Counter()
    node = Counter(); pos = Counter()

    # 1) tasks that already passed coverage in Stage 10
    for c in keep_direct:
        if c["final_test_count"] != 5:
            drop["not_exactly_5_tests"] += 1
            continue
        final.append({
            "source_id": c["source_id"], "problem_id": c["problem_id"],
            "node_type": c["node_type"], "start_line": c["start_line"],
            "end_line": c["end_line"], "mask_line_count": c["mask_line_count"],
            "mask_position_bin": c["mask_position_bin"],
            "origin": "stage10_direct",
            "final_test_count": 5,
            "mask_covering_test_count": c["mask_covering_test_count"],
            "tests": [{"stdin": t["stdin"], "mask_covering": t["mask_covering"],
                       "mask_body_lines_executed": t["mask_body_lines_executed"]}
                      for t in c["tests"]],
        })

    # 2) rescued tasks - re-trace all five so evidence is uniform
    for i, r in enumerate(rescued, 1):
        s = src[r["source_id"]]
        original = s["original_py"]
        lo, hi = r["start_line"], r["end_line"]
        stdins = [t["stdin"] for t in r["tests"]]
        if len(stdins) != 5 or len(set(stdins)) != 5:
            drop["rescued_not_5_unique_stdin"] += 1
            continue
        with ThreadPoolExecutor(max_workers=5) as ex:
            res = list(ex.map(lambda sd: run_traced(original, sd, timeout_seconds=TIMEOUT),
                              stdins))
        tests = []
        bad = False
        for sd, rr in zip(stdins, res):
            if rr["program_error"] is not None or rr["timed_out"] or not rr["stdout_raw"]:
                bad = True
                break
            lines = set(rr["executed_lines"])
            body = sorted(x for x in lines if lo < x <= hi)
            tests.append({"stdin": sd, "mask_covering": bool(body),
                          "mask_body_lines_executed": body})
        if bad:
            drop["rescued_failed_revalidation"] += 1
            continue
        ncov = sum(1 for t in tests if t["mask_covering"])
        if ncov < 1:
            drop["rescued_lost_coverage_on_retrace"] += 1
            continue
        final.append({
            "source_id": r["source_id"], "problem_id": r["problem_id"],
            "node_type": r["node_type"], "start_line": lo, "end_line": hi,
            "mask_line_count": s["mask_line_count"],
            "mask_position_bin": r["mask_position_bin"],
            "origin": "stage10b_rescued",
            "final_test_count": 5, "mask_covering_test_count": ncov,
            "tests": tests,
        })

    for f in final:
        cov_hist[f["mask_covering_test_count"]] += 1
        node[f["node_type"]] += 1
        pos[f["mask_position_bin"]] += 1

    with VerifiedJsonlWriter(MAN / "stage11_final_tests.jsonl", "stage11_final_tests") as out:
        for f in sorted(final, key=lambda x: x["problem_id"]):
            out.write(f)
        checks = out.checks

    n = len(final)
    total_cov = sum(f["mask_covering_test_count"] for f in final)
    rep = {
        "stage": 11,
        "tasks_before_coverage_filtering": before,
        "tasks_passing_coverage_directly": len(keep_direct),
        "tasks_rescued_by_stage10b": len(rescued),
        "tasks_dropped_zero_coverage": dropped_zero,
        "tasks_after_coverage_filtering": n,
        "drop_reasons": dict(drop),
        "coverage_distribution": {str(k): cov_hist[k] for k in sorted(cov_hist)},
        "mean_mask_covering_tests_per_task": round(total_cov / n, 3) if n else 0,
        "total_tests": n * 5,
        "total_mask_covering_tests": total_cov,
        "node_distribution": dict(node),
        "position_distribution": dict(pos),
        "origin_distribution": dict(Counter(f["origin"] for f in final)),
        "unique_problems": len({f["problem_id"] for f in final}),
        "elapsed_seconds": round(time.time() - start, 1),
        "integrity_checks": checks,
    }
    write_text_verified(REPORTS / "stage11_final_tests_report.json",
                        json.dumps(rep, indent=2) + "\n")
    print("\n[done]")
    print(json.dumps({k: v for k, v in rep.items() if k != "integrity_checks"}, indent=2))


if __name__ == "__main__":
    main()
