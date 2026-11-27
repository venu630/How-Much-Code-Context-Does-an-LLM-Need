#!/usr/bin/env python3
"""
Kit self-check. Verifies the dataset is intact and that all four models
reproduce 95/95 on the shipped baseline generations.

Run this after moving the kit, changing the extractor, or upgrading Python.
It calls no model and needs no credentials.
"""
import hashlib, importlib.util, json, subprocess, sys, tempfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common_kit as cf

spec = importlib.util.spec_from_file_location(
    "u", HERE / "58a_extract_unified_final454.py")
U = importlib.util.module_from_spec(spec); spec.loader.exec_module(U)

rows = cf.read_jsonl(cf.BENCHMARK_MANIFEST)
n = cf.EXPECTED_TASK_COUNT
checks = []
def rec(name, got, want):
    checks.append((name, got, want, got == want))

rec("manifest rows", len(rows), n)
rec("unique task ids", len(set(r["task_id"] for r in rows)), n)
rec("unique problem ids", len(set(r["problem_id"] for r in rows)), n)
rec("task directories", sum(1 for p in (cf.BENCHMARK_ROOT / "tasks").iterdir() if p.is_dir()), n)

files = one_mask = five = distinct = prompts = 0
for r in rows:
    d = cf.BENCHMARK_ROOT / "tasks" / r["task_id"]
    if all((d / f).exists() for f in ["masked.py", "description.json", "tests.json",
                                      "ground_truth.py", "original.py", "metadata.json"]):
        files += 1
    masked = cf.safe_read(d / "masked.py")
    one_mask += masked.count("[MASK]") == 1
    t = cf.load_tests(d / "tests.json")
    five += len(t) == cf.EXPECTED_TESTS_PER_TASK
    distinct += len(set(x["input"] for x in t)) == cf.EXPECTED_TESTS_PER_TASK
    prompts += (cf.PROMPT_ROOT / r["task_id"] / "prompt.txt").exists()

rec("all six task files", files, n)
rec("exactly one [MASK]", one_mask, n)
rec("exactly five tests", five, n)
rec("five distinct stdin", distinct, n)
rec("prompt present", prompts, n)

tmp = Path(tempfile.mkdtemp())
gt = 0
for r in rows:
    d = cf.BENCHMARK_ROOT / "tasks" / r["task_id"]
    code = U.replace_mask_line(cf.safe_read(d / "masked.py"),
                               cf.safe_read(d / "ground_truth.py").rstrip("\n"))
    ok, _ = U.syntax_check(code)
    if ok:
        sol = tmp / (r["task_id"] + ".py"); sol.write_text(code, encoding="utf-8")
        p, _ = U.evaluate_variant(solution_path=sol, tests=cf.load_tests(d / "tests.json"),
                                  timeout_seconds=8)
        gt += p == cf.EXPECTED_TESTS_PER_TASK
rec("ground truth passes 5/5", gt, n)

for key in ["qwen", "claude", "gpt", "glm"]:
    good = 0
    for r in rows:
        tid = r["task_id"]
        d = cf.BENCHMARK_ROOT / "tasks" / tid
        masked = cf.safe_read(d / "masked.py")
        tests = cf.load_tests(d / "tests.json")
        raw = U.safe_read(cf.KIT_ROOT / "baseline_generations" / key / tid / "raw_completion.txt")
        best = 0
        for _, frag in U.make_variants(raw, masked):
            code = U.replace_mask_line(masked, frag)
            ok, _ = U.syntax_check(code)
            if not ok:
                continue
            sol = tmp / ("%s_%s.py" % (key, tid)); sol.write_text(code, encoding="utf-8")
            p, _ = U.evaluate_variant(solution_path=sol, tests=tests, timeout_seconds=8)
            best = max(best, p)
            if best == cf.EXPECTED_TESTS_PER_TASK:
                break
        good += best == cf.EXPECTED_TESTS_PER_TASK
    rec("%s baseline reproduces 5/5" % key, good, n)

print("KIT SELF-CHECK  %s" % cf.KIT_ROOT)
print("=" * 62)
for name, got, want, ok in checks:
    print("%-5s %-34s %3d / %d" % ("PASS" if ok else "FAIL", name, got, want))
print()
print(Counter(r["node_type"] for r in rows))
print("ALL CHECKS PASSED" if all(c[3] for c in checks) else "FAILURES PRESENT")
sys.exit(0 if all(c[3] for c in checks) else 1)
