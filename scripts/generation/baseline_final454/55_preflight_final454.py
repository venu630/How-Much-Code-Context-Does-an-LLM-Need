#!/usr/bin/env python3
"""
Final-454 benchmark preflight.

Read-only. This script never repairs the benchmark. If a check fails it
reports the failing tasks and exits non-zero so the problem can be raised
before any inference is run.

Required checks:

  manifest rows                     454
  unique task ids                   454
  unique problem ids                454
  task directories                  454
  masked.py / description.json / tests.json present
  exactly one [MASK] per task
  exactly five tests per task
  five distinct stdin values per task
  at least one mask-covering test per task
  description leakage audit passed

Additional integrity checks:

  expected_output agrees with expected_output_b64 and expected_output_sha256
  reconstructed_sha256 equals original_sha256
  ground truth text does not appear in the description
  ground truth text does not appear in the built prompt

The prompt privacy inspection runs only when the prepared manifest exists.
"""

import argparse
import base64
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import common_final454 as cf

REPORT_PATH = cf.PROJECT_ROOT / "experiments/final454_prompts/preflight_final454_report.json"

MIN_GROUND_TRUTH_CHARS_FOR_LEAKAGE_TEST = 20


class Check:
    def __init__(self):
        self.checks = []

    def record(self, name, passed_count, expected_count, failures=None,
               fatal=True):
        self.checks.append(
            {
                "check": name,
                "passed": passed_count,
                "expected": expected_count,
                "ok": passed_count == expected_count,
                "fatal": fatal,
                "failing_tasks": (failures or [])[:20],
                "failing_task_count": len(failures or []),
            }
        )

    def all_fatal_ok(self):
        return all(c["ok"] for c in self.checks if c["fatal"])


def normalize_code(text):
    return "\n".join(
        line.rstrip() for line in text.strip().splitlines() if line.strip()
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", default=str(cf.BENCHMARK_MANIFEST))
    args = parser.parse_args()

    manifest_path = Path(args.manifest)
    rows = cf.read_jsonl(manifest_path)

    expected = cf.EXPECTED_TASK_COUNT
    check = Check()

    check.record("manifest_rows", len(rows), expected)

    task_ids = [r.get("task_id") for r in rows]
    problem_ids = [r.get("problem_id") for r in rows]

    check.record("unique_task_ids", len(set(task_ids)), expected)
    check.record("unique_problem_ids", len(set(problem_ids)), expected)

    tasks_root = cf.BENCHMARK_ROOT / "tasks"
    task_dirs = sorted(
        p.name for p in tasks_root.iterdir() if p.is_dir()
    )
    check.record("task_directories", len(task_dirs), expected)

    present = Counter()
    single_mask = []
    five_tests = []
    distinct_stdin = []
    mask_covered = []
    leakage_pass = []
    output_b64_ok = []
    output_sha_ok = []
    reconstruction_ok = []
    description_leak_free = []

    fail = {
        "missing_files": [],
        "single_mask": [],
        "five_tests": [],
        "distinct_stdin": [],
        "mask_covered": [],
        "leakage_pass": [],
        "output_b64": [],
        "output_sha": [],
        "reconstruction": [],
        "description_leak": [],
    }

    for row in rows:
        task_id = row["task_id"]

        masked_path = cf.resolve_benchmark_path(row["masked_path"])
        description_path = cf.resolve_benchmark_path(row["description_path"])
        tests_path = cf.resolve_benchmark_path(row["tests_path"])
        ground_truth_path = cf.resolve_benchmark_path(row["ground_truth_path"])

        missing = [
            name
            for name, path in [
                ("masked.py", masked_path),
                ("description.json", description_path),
                ("tests.json", tests_path),
                ("ground_truth.py", ground_truth_path),
            ]
            if not path.exists()
        ]

        if missing:
            fail["missing_files"].append({"task_id": task_id, "missing": missing})
            continue

        present["masked.py"] += 1
        present["description.json"] += 1
        present["tests.json"] += 1

        masked_code = cf.safe_read(masked_path)

        if masked_code.count("[MASK]") == 1:
            single_mask.append(task_id)
        else:
            fail["single_mask"].append(task_id)

        payload = json.loads(tests_path.read_text(encoding="utf-8"))
        raw_tests = payload["tests"] if isinstance(payload, dict) else payload

        if len(raw_tests) == cf.EXPECTED_TESTS_PER_TASK:
            five_tests.append(task_id)
        else:
            fail["five_tests"].append(task_id)

        stdins = [t.get("stdin", t.get("input")) for t in raw_tests]
        if len(set(stdins)) == len(stdins):
            distinct_stdin.append(task_id)
        else:
            fail["distinct_stdin"].append(task_id)

        covering = sum(1 for t in raw_tests if t.get("mask_covering"))
        if covering >= 1:
            mask_covered.append(task_id)
        else:
            fail["mask_covered"].append(task_id)

        b64_ok = True
        sha_ok = True
        for test in raw_tests:
            expected_output = test.get("expected_output", "")

            if "expected_output_b64" in test:
                decoded = base64.b64decode(
                    test["expected_output_b64"]
                ).decode("utf-8", errors="replace")
                if decoded != expected_output:
                    b64_ok = False

            if "expected_output_sha256" in test:
                digest = hashlib.sha256(
                    expected_output.encode("utf-8")
                ).hexdigest()
                if digest != test["expected_output_sha256"]:
                    sha_ok = False

        (output_b64_ok if b64_ok else fail["output_b64"]).append(task_id)
        (output_sha_ok if sha_ok else fail["output_sha"]).append(task_id)

        if row.get("description_leakage_audit_pass") is True:
            leakage_pass.append(task_id)
        else:
            fail["leakage_pass"].append(task_id)

        if (
            row.get("reconstruction_success") is True
            and row.get("reconstructed_sha256") == row.get("original_sha256")
        ):
            reconstruction_ok.append(task_id)
        else:
            fail["reconstruction"].append(task_id)

        ground_truth = normalize_code(cf.safe_read(ground_truth_path))
        description_text = description_path.read_text(encoding="utf-8")

        if (
            len(ground_truth) >= MIN_GROUND_TRUTH_CHARS_FOR_LEAKAGE_TEST
            and ground_truth in description_text
        ):
            fail["description_leak"].append(task_id)
        else:
            description_leak_free.append(task_id)

    check.record("masked_py_present", present["masked.py"], expected)
    check.record("description_json_present", present["description.json"], expected)
    check.record("tests_json_present", present["tests.json"], expected)
    check.record("one_mask_per_task", len(single_mask), expected, fail["single_mask"])
    check.record("five_tests_per_task", len(five_tests), expected, fail["five_tests"])
    check.record("distinct_stdin_per_task", len(distinct_stdin), expected, fail["distinct_stdin"])
    check.record("mask_covered_tasks", len(mask_covered), expected, fail["mask_covered"])
    check.record("description_leakage_audit_pass", len(leakage_pass), expected, fail["leakage_pass"])
    check.record("expected_output_b64_consistent", len(output_b64_ok), expected, fail["output_b64"])
    check.record("expected_output_sha256_consistent", len(output_sha_ok), expected, fail["output_sha"])
    check.record("reconstruction_sha_matches_original", len(reconstruction_ok), expected, fail["reconstruction"])
    check.record("ground_truth_absent_from_description", len(description_leak_free), expected, fail["description_leak"])

    # Prompt privacy inspection, only if prompts have been prepared.
    prompt_inspection = {"ran": False}

    if cf.PREPARED_MANIFEST.exists():
        prepared = cf.read_jsonl(cf.PREPARED_MANIFEST)
        prompt_clean = []
        prompt_leaks = []
        expected_output_echo = []

        by_task = {r["task_id"]: r for r in rows}

        for prepared_row in prepared:
            task_id = prepared_row["task_id"]
            prompt = cf.safe_read(prepared_row["final_prompt_path"])

            ground_truth_path = cf.resolve_benchmark_path(
                by_task[task_id]["ground_truth_path"]
            )
            ground_truth = normalize_code(cf.safe_read(ground_truth_path))

            leaked = (
                len(ground_truth) >= MIN_GROUND_TRUTH_CHARS_FOR_LEAKAGE_TEST
                and ground_truth in prompt
            )

            if leaked:
                prompt_leaks.append(task_id)
            else:
                prompt_clean.append(task_id)

            tests = cf.load_tests(
                cf.resolve_benchmark_path(by_task[task_id]["tests_path"])
            )
            for test in tests:
                value = str(test["expected_output"]).strip()
                if len(value) >= 8 and value in prompt:
                    expected_output_echo.append(task_id)
                    break

        check.record(
            "ground_truth_absent_from_prompt",
            len(prompt_clean),
            len(prepared),
            prompt_leaks,
        )

        prompt_inspection = {
            "ran": True,
            "prepared_manifest": str(cf.PREPARED_MANIFEST),
            "prompts_checked": len(prepared),
            "prompts_without_ground_truth": len(prompt_clean),
            "prompts_containing_ground_truth": len(prompt_leaks),
            "prompts_echoing_an_expected_output_8_chars_or_more": len(
                expected_output_echo
            ),
            "expected_output_echo_note": (
                "informational only. A short expected output can legitimately "
                "appear as a literal inside the masked source."
            ),
            "expected_output_echo_tasks": expected_output_echo[:20],
        }

    node_distribution = Counter(r["node_type"] for r in rows)
    position_distribution = Counter(r["mask_position_bin"] for r in rows)
    mask_covering_distribution = Counter(
        r["mask_covering_test_count"] for r in rows
    )

    report = {
        "manifest": str(manifest_path),
        "benchmark_root": str(cf.BENCHMARK_ROOT),
        "expected_task_count": expected,
        "checks": check.checks,
        "all_required_checks_passed": check.all_fatal_ok(),
        "node_distribution": dict(sorted(node_distribution.items())),
        "position_distribution": dict(sorted(position_distribution.items())),
        "mask_covering_test_count_distribution": dict(
            sorted(mask_covering_distribution.items())
        ),
        "prompt_privacy_inspection": prompt_inspection,
    }

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print("=" * 72)
    print("FINAL-454 BENCHMARK PREFLIGHT")
    print("=" * 72)

    for entry in check.checks:
        status = "PASS" if entry["ok"] else "FAIL"
        print(
            f"{status:<5} {entry['check']:<44} "
            f"{entry['passed']}/{entry['expected']}"
        )
        if not entry["ok"] and entry["failing_tasks"]:
            print(f"      failing: {entry['failing_tasks']}")

    print()
    print(f"node distribution:     {dict(node_distribution)}")
    print(f"position distribution: {dict(position_distribution)}")
    print(
        "mask covering tests:   "
        f"{dict(sorted(mask_covering_distribution.items()))}"
    )
    print()

    if prompt_inspection["ran"]:
        print("Prompt privacy inspection:")
        print(f"  prompts checked:                 {prompt_inspection['prompts_checked']}")
        print(f"  containing ground truth:         {prompt_inspection['prompts_containing_ground_truth']}")
        print(f"  echoing an expected output:      {prompt_inspection['prompts_echoing_an_expected_output_8_chars_or_more']} (informational)")
    else:
        print("Prompt privacy inspection: skipped, prepared manifest not built yet")

    print()
    print(f"report: {REPORT_PATH}")

    if not check.all_fatal_ok():
        print()
        print("PREFLIGHT FAILED. The benchmark was not modified.")
        return 1

    print()
    print("PREFLIGHT PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
