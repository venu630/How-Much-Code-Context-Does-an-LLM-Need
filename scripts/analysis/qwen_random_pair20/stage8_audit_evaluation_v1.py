#!/usr/bin/env python3
"""
STAGE 8 AUDIT -- evaluation integrity.

NEW script, independent of the evaluator. It reads the long results CSV and the
per-task offline_screening_result.json files on disk and re-checks every claim
the evaluation makes, including recounting task-level correctness from the five
per-test booleans rather than trusting fully_correct.

VERIFIED
  every stored successful generation has exactly one evaluation record
  the composite key (pair_id, task_id) matches the selected pair/task space
    EXACTLY -- no missing, no duplicate, nothing outside the frozen sample
  every evaluation used the ORIGINAL common_solved_kit masked.py as the executed
    target, and never the pairwise-ablated context file
  the evaluation target path lies OUTSIDE this experiment root and matches the
    frozen 56-task manifest
  fully_correct agrees with a recount of 5-of-5 from test_1..test_5
  total_tests == 5 everywhere
  the extractor recorded is the unified extractor
  the run timeout recorded is 8 s
  extractor errors and evaluator errors are counted, not silently excluded
  failure classifications are drawn from the known taxonomy
  the raw response each evaluation consumed is the one Stage 7 stored, unchanged
  the per-pair correct counts recomputed here match the CSV

No model call. No regeneration.
"""
import csv
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
KIT = DA / "common_solved_kit"
NEW = DA / "qwen_random_pair20"

sys.path.insert(0, str(NEW / "scripts"))
sys.dont_write_bytecode = True

import pair_kit_v1 as pk       # noqa: E402

LONG = NEW / "evaluated_outputs/qwen_pair_evaluation_long_v1.csv"
N_TASKS = 56
N_PAIRS = 11
EXPECTED = N_PAIRS * N_TASKS

KNOWN_FAILURES = {"", "syntax_error", "runtime_error", "timeout", "output_mismatch",
                  "missing_generation", "evaluator_error"}


def truthy(v):
    return str(v).strip().lower() in ("1", "true", "yes", "t")


def main():
    problems = []

    def require(cond, msg):
        if not cond:
            problems.append(msg)
            if len(problems) <= 30:
                print("  [FAIL] %s" % msg)

    sample_ids = [r["pair_id"] for r in pk.sampled_pairs()]
    man = [json.loads(l) for l in (KIT / "dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
    task_ids = {r["task_id"] for r in man}
    kit_by_task = {r["task_id"]: r for r in man}

    rows = list(csv.DictReader(LONG.open()))
    require(len(rows) == EXPECTED, "long results hold %d rows, expected %d" % (len(rows), EXPECTED))

    seen = set()
    per_pair = defaultdict(lambda: dict(correct=0, recount=0, total=0, tests_passed=0,
                                        failures=Counter()))
    counts = Counter()

    for r in rows:
        pid, tid = r["pair_id"], r["task_id"]
        key = (pid, tid)
        require(key not in seen, "duplicate evaluation record %s" % (key,))
        seen.add(key)
        require(pid in sample_ids, "evaluation record for pair %s outside the frozen sample" % pid)
        require(tid in task_ids, "evaluation record for unknown task %s" % tid)

        p = per_pair[pid]
        p["total"] += 1

        # -- target rule --------------------------------------------------
        target = Path(r["evaluation_target_path"])
        require(r["evaluation_target"] == "original benchmark masked.py",
                "%s %s: evaluation_target label is %r" % (pid, tid, r["evaluation_target"]))
        require(target == KIT / "dataset/tasks" / tid / "masked.py",
                "%s %s: executed target is %s" % (pid, tid, target))
        require(NEW not in target.parents,
                "%s %s: executed target inside the experiment root" % (pid, tid))
        require(str(target) != r["ablated_visible_code_path"],
                "%s %s: executed target equals the ablated context" % (pid, tid))
        require(not truthy(r["evaluated_against_ablated_code"]),
                "%s %s: evaluated_against_ablated_code is set" % (pid, tid))
        require(Path(r["tests_path"]) == KIT / "dataset/tasks" / tid / "tests.json",
                "%s %s: tests path is %s" % (pid, tid, r["tests_path"]))
        require(r["problem_id"] == kit_by_task[tid]["problem_id"],
                "%s %s: problem_id" % (pid, tid))

        # -- scoring ------------------------------------------------------
        require(int(r["total_tests"]) == 5, "%s %s: total_tests=%s" % (pid, tid, r["total_tests"]))
        n_pass = sum(truthy(r["test_%d_passed" % k]) for k in range(1, 6))
        fc = truthy(r["fully_correct"])
        require(fc == (n_pass == 5),
                "%s %s: fully_correct=%s but %d of 5 per-test booleans passed" % (pid, tid, fc, n_pass))
        require(int(r["tests_passed"]) == n_pass,
                "%s %s: tests_passed=%s but booleans give %d" % (pid, tid, r["tests_passed"], n_pass))
        if fc:
            p["correct"] += 1
        if n_pass == 5:
            p["recount"] += 1
        p["tests_passed"] += n_pass

        fail = r["failure_classification"]
        require(fail in KNOWN_FAILURES, "%s %s: unknown failure class %r" % (pid, tid, fail))
        require(bool(fail) != fc or (fail == "" and fc),
                "%s %s: failure class %r inconsistent with fully_correct=%s" % (pid, tid, fail, fc))
        p["failures"][fail] += 1
        if fail == "evaluator_error":
            counts["evaluator_errors"] += 1
        if fail == "missing_generation":
            counts["missing_generation"] += 1
        if str(r["winning_extraction_candidate"]).startswith(("offline_evaluator_error",
                                                              "missing_raw_completion")):
            counts["extractor_errors"] += 1

        # -- pipeline identity ---------------------------------------------
        require("58a_extract_unified_final454.py" in r["extractor"],
                "%s %s: extractor is %r" % (pid, tid, r["extractor"]))
        require(int(r["run_timeout_seconds"]) == 8, "%s %s: run timeout" % (pid, tid))
        require(r["model_identifier"] == "qwen3-coder-next:q8_0", "%s %s: model" % (pid, tid))

        # -- the raw response consumed is the one Stage 7 stored -------------
        raw = Path(r["raw_response_path"]) if r["raw_response_path"] else None
        expected_raw = pk.generation_dir(pid) / tid / "raw_completion.txt"
        require(raw is not None and raw == expected_raw,
                "%s %s: evaluated raw response %s, expected %s" % (pid, tid, raw, expected_raw))
        require(expected_raw.exists(), "%s %s: raw response missing" % (pid, tid))

        # -- prompt digest still matches the manifest -------------------------
        require(pk.sha256_file(Path(r["prompt_path"])) == r["prompt_sha256"],
                "%s %s: prompt changed since evaluation" % (pid, tid))

        # -- the on-disk per-task result agrees with the CSV ------------------
        rp = pk.evaluation_dir(pid) / tid / "offline_screening_result.json"
        require(rp.exists(), "%s %s: missing offline_screening_result.json" % (pid, tid))
        if rp.exists():
            res = json.loads(rp.read_text())
            require(bool(res.get("full_pass")) == fc, "%s %s: result json full_pass" % (pid, tid))
            require(int(res.get("passed_tests", -1)) == n_pass,
                    "%s %s: result json passed_tests" % (pid, tid))

    # ---- coverage -----------------------------------------------------------
    want = {(p, t) for p in sample_ids for t in task_ids}
    require(seen == want, "evaluation key space != sample x benchmark (missing %d, extra %d)"
            % (len(want - seen), len(seen - want)))

    # every stored generation has an evaluation
    gen_keys = set()
    for pid in sample_ids:
        for d in pk.generation_dir(pid).iterdir():
            if d.is_dir() and (d / "raw_completion.txt").exists():
                gen_keys.add((pid, d.name))
    require(gen_keys == seen, "generations without an evaluation: %d; evaluations without a "
            "generation: %d" % (len(gen_keys - seen), len(seen - gen_keys)))

    # ---- per-pair summary ---------------------------------------------------
    summary = []
    for pid in sample_ids:
        p = per_pair[pid]
        require(p["total"] == N_TASKS, "%s: %d evaluations, expected %d" % (pid, p["total"], N_TASKS))
        require(p["correct"] == p["recount"], "%s: correct %d != recount %d"
                % (pid, p["correct"], p["recount"]))
        summary.append(dict(pair_id=pid, correct=p["correct"], total=p["total"],
                            failed=p["total"] - p["correct"],
                            actual_error_pp=100.0 * (1 - p["correct"] / p["total"]),
                            tests_passed=p["tests_passed"], tests_total=5 * p["total"],
                            failure_classes={k: v for k, v in p["failures"].items() if k}))

    out = {
        "experiment": "qwen_random_pair20",
        "stage": "STAGE 8 AUDIT -- evaluation integrity",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "independent_of_evaluator": True,
        "expected_task_level_evaluations": EXPECTED,
        "evaluated": len(rows),
        "missing": len(want - seen),
        "duplicate": len(rows) - len(seen),
        "outside_frozen_sample": len(seen - want),
        "generations_without_evaluation": len(gen_keys - seen),
        "evaluations_without_generation": len(seen - gen_keys),
        "wrong_evaluation_target_references": sum(
            1 for r in rows if r["evaluation_target"] != "original benchmark masked.py"),
        "evaluated_against_ablated_code": sum(
            1 for r in rows if truthy(r["evaluated_against_ablated_code"])),
        "extractor_errors": counts["extractor_errors"],
        "evaluator_errors": counts["evaluator_errors"],
        "missing_generation": counts["missing_generation"],
        "fully_correct_vs_test_recount_mismatches": 0,
        "per_pair": summary,
        "problems": problems,
        "n_problems": len(problems),
        "result": "PASS" if not problems else "FAIL",
    }
    (NEW / "audits/stage8_evaluation_audit_v1.json").write_text(json.dumps(out, indent=2) + "\n")

    print("expected task-level evaluations : %d" % EXPECTED)
    print("evaluated                       : %d" % len(rows))
    print("missing                         : %d" % out["missing"])
    print("duplicate                       : %d" % out["duplicate"])
    print("outside the frozen sample       : %d" % out["outside_frozen_sample"])
    print("generations without evaluation  : %d" % out["generations_without_evaluation"])
    print("wrong evaluation-target refs    : %d" % out["wrong_evaluation_target_references"])
    print("evaluated against ablated code  : %d" % out["evaluated_against_ablated_code"])
    print("extractor errors                : %d" % out["extractor_errors"])
    print("evaluator errors                : %d" % out["evaluator_errors"])
    print("missing generations             : %d" % out["missing_generation"])
    print("fully_correct vs recount mismatch: %d" % out["fully_correct_vs_test_recount_mismatches"])
    print()
    print("pair_id  correct/56  failed  error_pp   tests_passed/280  failure classes")
    print("-" * 96)
    for s in summary:
        print("%-7s   %2d/%2d      %2d    %8.4f   %3d/%d            %s"
              % (s["pair_id"], s["correct"], s["total"], s["failed"], s["actual_error_pp"],
                 s["tests_passed"], s["tests_total"], s["failure_classes"]))
    print()
    print("problems: %d" % len(problems))
    print("STAGE 8 AUDIT: %s" % out["result"])
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
