#!/usr/bin/env python3
"""Verify the common-solved dataset: structure, fidelity to source, and that all
four models still score 5/5 when evaluated against the copied files."""
import hashlib, importlib.util, json, sys, tempfile
from collections import Counter
from pathlib import Path
sys.path.insert(0, "scripts/baseline_final454")
import common_final454 as cf

DEST = cf.PROJECT_ROOT / "data/final_benchmark/common_solved_all4"
spec = importlib.util.spec_from_file_location(
    "u", "scripts/baseline_final454/58a_extract_unified_final454.py")
U = importlib.util.module_from_spec(spec); spec.loader.exec_module(U)

MODELS = [
    ("qwen", "experiments/qwen_final454/offline_outputs/qwen3_coder_next_q8/qwen_offline_screening_results.jsonl"),
    ("claude", "experiments/claude46_final454/offline_outputs/claude46/claude_offline_screening_results.jsonl"),
    ("gpt", "experiments/gpt54mini_final454/offline_outputs/gpt54mini/gpt_offline_screening_results.jsonl"),
    ("glm", "experiments/glm45air_final454/offline_outputs/glm45air_q5km/glm_offline_screening_results.jsonl"),
]

rows = cf.read_jsonl(DEST / "manifest.jsonl")
n = len(rows)
src = {r["task_id"]: r for r in cf.read_jsonl(cf.BENCHMARK_MANIFEST)}
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

checks = []
def rec(name, got, want):
    checks.append((name, got, want, got == want))

rec("manifest rows", n, 56)
rec("unique task ids", len(set(r["task_id"] for r in rows)), 56)
rec("unique problem ids", len(set(r["problem_id"] for r in rows)), 56)
rec("task directories", sum(1 for p in (DEST / "tasks").iterdir() if p.is_dir()), 56)

files_ok = one_mask = five_tests = distinct_stdin = digest_ok = recon_ok = 0
for r in rows:
    d = DEST / "tasks" / r["task_id"]
    if all((d / f).exists() for f in
           ["masked.py", "description.json", "tests.json", "ground_truth.py",
            "original.py", "metadata.json"]):
        files_ok += 1
    masked = cf.safe_read(d / "masked.py")
    if masked.count("[MASK]") == 1:
        one_mask += 1
    tests = cf.load_tests(d / "tests.json")
    if len(tests) == 5:
        five_tests += 1
    if len(set(t["input"] for t in tests)) == 5:
        distinct_stdin += 1
    s = cf.BENCHMARK_ROOT / "tasks" / r["task_id"]
    if all(sha(d / f) == sha(s / f) for f in
           ["masked.py", "tests.json", "ground_truth.py", "original.py"]):
        digest_ok += 1
    if sha(d / "original.py") == sha(s / "original.py") and \
       src[r["task_id"]]["reconstructed_sha256"] == src[r["task_id"]]["original_sha256"]:
        recon_ok += 1

rec("all six files present", files_ok, 56)
rec("exactly one [MASK]", one_mask, 56)
rec("exactly five tests", five_tests, 56)
rec("five distinct stdin", distinct_stdin, 56)
rec("byte-identical to source", digest_ok, 56)
rec("reconstruction digest intact", recon_ok, 56)

# decisive check: ground truth must pass 5/5 against the copied files
tmp = Path(tempfile.mkdtemp())
gt_pass = 0
for r in rows:
    d = DEST / "tasks" / r["task_id"]
    masked = cf.safe_read(d / "masked.py")
    gt = cf.safe_read(d / "ground_truth.py")
    tests = cf.load_tests(d / "tests.json")
    code = U.replace_mask_line(masked, gt.rstrip("\n"))
    ok, _ = U.syntax_check(code)
    if ok:
        sol = tmp / (r["task_id"] + "_gt.py"); sol.write_text(code, encoding="utf-8")
        p, _ = U.evaluate_variant(solution_path=sol, tests=tests, timeout_seconds=8)
        gt_pass += (p == 5)
rec("ground truth passes 5/5", gt_pass, 56)

# decisive check: each model's saved completion re-evaluated against the COPY
per_model = {}
for key, path in MODELS:
    res = {r["task_id"]: r for r in (json.loads(l) for l in open(path))}
    good = 0
    for r in rows:
        tid = r["task_id"]
        d = DEST / "tasks" / tid
        masked = cf.safe_read(d / "masked.py")
        tests = cf.load_tests(d / "tests.json")
        raw = U.safe_read(res[tid]["raw_completion_path"])
        best = 0
        for _, frag in U.make_variants(raw, masked):
            code = U.replace_mask_line(masked, frag)
            ok, _ = U.syntax_check(code)
            if not ok:
                continue
            sol = tmp / ("%s_%s.py" % (key, tid)); sol.write_text(code, encoding="utf-8")
            p, _ = U.evaluate_variant(solution_path=sol, tests=tests, timeout_seconds=8)
            best = max(best, p)
            if best == 5:
                break
        good += (best == 5)
    per_model[key] = good
    rec("%s scores 5/5 on the copy" % key, good, 56)

print("VERIFICATION OF %s" % DEST)
print("=" * 74)
for name, got, want, ok in checks:
    print("%-5s %-36s %3d / %d" % ("PASS" if ok else "FAIL", name, got, want))
print()
print("node distribution:     %s" % dict(sorted(Counter(r["node_type"] for r in rows).items())))
print("position distribution: %s" % dict(sorted(Counter(r["mask_position_bin"] for r in rows).items())))
print()
print("ALL CHECKS PASSED" if all(c[3] for c in checks) else "FAILURES PRESENT")
