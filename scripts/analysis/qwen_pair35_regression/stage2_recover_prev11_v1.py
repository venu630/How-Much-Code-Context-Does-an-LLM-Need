#!/usr/bin/env python3
"""
STAGE 2 -- recover the 11 previously executed pair errors.

NEW script. It READS the qwen_random_pair20 tree and writes only into
qwen_pair35_regression. No pair is re-executed, no model is called, no
benchmark program is run, and no beta or anchor quantity is computed.

The 11 errors are not simply copied from the earlier summary. `correct` is
INDEPENDENTLY RECOUNTED from the prior experiment's task-level evaluation
records -- recounting 5-of-5 from the five per-test booleans -- and the recount
is required to agree with the stored summary before either is used. A third
check confirms the arithmetic E = 100(1 - correct/56) reproduces the stored
actual_error_pp.

Each recovered pair is also checked for membership of the 55-pair population
enumerated in Stage 1, and its e_i / e_j are checked against that manifest.
"""
import csv
import hashlib
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
P20 = DA / "qwen_random_pair20"
NEW = DA / "qwen_pair35_regression"

PREV_SUMMARY = P20 / "analysis/qwen_random_11_pairs_results.csv"
PREV_LONG = P20 / "evaluated_outputs/qwen_pair_evaluation_long_v1.csv"
PREV_SAMPLE = P20 / "manifests/random_11_pairs_seed42.csv"
POP = NEW / "manifests/all_55_pairs.csv"
OUT = NEW / "analysis/previous_11_actual_pair_errors.csv"
META = NEW / "analysis/previous_11_actual_pair_errors_metadata.json"

N_TASKS = 56
N_PREV = 11
TOL = 1e-9


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def truthy(v):
    return str(v).strip().lower() in ("1", "true", "yes", "t")


def main():
    problems = []

    def require(cond, msg):
        if not cond:
            problems.append(msg)
            print("  [FAIL] %s" % msg)

    pop = {r["pair_id"]: r for r in csv.DictReader(POP.open())}
    require(len(pop) == 55, "population manifest has %d rows" % len(pop))

    summary = list(csv.DictReader(PREV_SUMMARY.open()))
    require(len(summary) == N_PREV, "prior summary has %d rows" % len(summary))
    require(len({r["pair_id"] for r in summary}) == N_PREV, "prior summary pair ids not unique")

    # ---- independent recount from the prior task-level records -------------
    recount = Counter()
    total = Counter()
    seen_keys = set()
    gen_err = Counter()
    eval_err = Counter()
    for r in csv.DictReader(PREV_LONG.open()):
        pid, tid = r["pair_id"], r["task_id"]
        key = (pid, tid)
        require(key not in seen_keys, "duplicate task-level record %s" % (key,))
        seen_keys.add(key)
        total[pid] += 1
        n_pass = sum(truthy(r["test_%d_passed" % k]) for k in range(1, 6))
        require(int(r["total_tests"]) == 5, "%s %s: total_tests=%s" % (pid, tid, r["total_tests"]))
        if n_pass == 5:
            recount[pid] += 1
        # the executed program must have been the ORIGINAL benchmark file
        require(r["evaluation_target"] == "original benchmark masked.py",
                "%s %s: evaluation_target=%r" % (pid, tid, r["evaluation_target"]))
        require(not truthy(r["evaluated_against_ablated_code"]),
                "%s %s: evaluated against ablated code" % (pid, tid))
        if r["failure_classification"] == "missing_generation":
            gen_err[pid] += 1
        if r["failure_classification"] == "evaluator_error":
            eval_err[pid] += 1
    require(len(seen_keys) == N_PREV * N_TASKS,
            "prior task-level records: %d, expected %d" % (len(seen_keys), N_PREV * N_TASKS))

    # ---- assemble ----------------------------------------------------------
    rows = []
    for s in sorted(summary, key=lambda r: int(r["sample_order"])):
        pid = s["pair_id"]
        require(pid in pop, "prior pair %s is not in the 55-pair population" % pid)
        require(total[pid] == N_TASKS, "%s: %d task records, expected %d"
                % (pid, total[pid], N_TASKS))

        stored_correct = int(s["correct"])
        my_correct = recount[pid]
        require(my_correct == stored_correct,
                "%s: recount %d != stored %d" % (pid, my_correct, stored_correct))

        E = 100.0 * (1.0 - my_correct / N_TASKS)
        require(abs(E - float(s["actual_error_pp"])) < TOL,
                "%s: recomputed E %.12f != stored %.12f" % (pid, E, float(s["actual_error_pp"])))
        require(int(s["failed_tasks"]) == N_TASKS - my_correct, "%s: failed_tasks" % pid)
        require(int(s["generation_errors"]) == 0 and int(s["evaluation_errors"]) == 0,
                "%s: prior run recorded errors" % pid)
        require(gen_err[pid] == 0 and eval_err[pid] == 0,
                "%s: prior task records show generation/evaluator errors" % pid)

        p = pop[pid]
        require(abs(float(p["e_i"]) - float(s["e_i"])) < TOL, "%s: e_i differs" % pid)
        require(abs(float(p["e_j"]) - float(s["e_j"])) < TOL, "%s: e_j differs" % pid)
        require(p["category_i"] == s["category_i"] and p["category_j"] == s["category_j"],
                "%s: categories differ" % pid)

        rows.append({
            "pair_id": pid,
            "category_i": p["category_i"],
            "category_j": p["category_j"],
            "category_i_name": p["category_i_name"],
            "category_j_name": p["category_j_name"],
            "correct": my_correct,
            "total_tasks": N_TASKS,
            "failed_tasks": N_TASKS - my_correct,
            "actual_error_pp": E,
            "e_i": float(p["e_i"]),
            "e_j": float(p["e_j"]),
            "sum_atomic_error": float(p["sum_atomic_error"]),
            "measurement_source": "qwen_random_pair20 (20% random-pair experiment)",
            "rerun_in_this_experiment": False,
        })

    require(len(rows) == N_PREV, "assembled %d rows" % len(rows))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)

    meta = {
        "experiment": "qwen_pair35_regression",
        "stage": "STAGE 2 -- recover the previous 11 actual pair errors",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "pairs_recovered": len(rows),
        "pairs_rerun": 0,
        "model_calls": 0,
        "benchmark_programs_executed": 0,
        "beta_calculated": False,
        "correct_independently_recounted": True,
        "recount_basis": "5-of-5 from test_1_passed..test_5_passed in the prior task-level records",
        "task_level_records_read": len(seen_keys),
        "all_pairs_in_population": True,
        "sources": [
            {"role": "prior pair summary", "path": str(PREV_SUMMARY), "sha256": sha256_file(PREV_SUMMARY)},
            {"role": "prior task-level results", "path": str(PREV_LONG), "sha256": sha256_file(PREV_LONG)},
            {"role": "prior sample manifest", "path": str(PREV_SAMPLE), "sha256": sha256_file(PREV_SAMPLE)},
            {"role": "population manifest", "path": str(POP), "sha256": sha256_file(POP)},
        ],
        "output": {"path": str(OUT), "sha256": sha256_file(OUT)},
        "problems": problems,
        "status": "PASS" if not problems else "FAIL",
    }
    META.write_text(json.dumps(meta, indent=2) + "\n")

    print("pairs recovered            : %d" % len(rows))
    print("task-level records recounted: %d" % len(seen_keys))
    print("pairs re-executed          : 0   model calls: 0")
    print()
    print("pair_id  categories                                          corr/56  fail  E_actual_pp      x")
    print("-" * 104)
    for r in rows:
        print("%-7s  %-48s  %2d/56   %3d  %11.6f  %7.4f"
              % (r["pair_id"], "%s+%s" % (r["category_i_name"], r["category_j_name"]),
                 r["correct"], r["failed_tasks"], r["actual_error_pp"], r["sum_atomic_error"]))
    print()
    print("sha256 previous_11_actual_pair_errors.csv: %s" % meta["output"]["sha256"])
    print("problems: %d" % len(problems))
    print("STAGE 2: %s" % meta["status"])
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
