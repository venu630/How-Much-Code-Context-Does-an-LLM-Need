#!/usr/bin/env python
"""Per-model study (588 benchmark): two verdict-preserving early stops in a per-model kit's evaluator.

1. 52a evaluate_variant: after CONSECUTIVE_TIMEOUT_STOP (=10) consecutive inputs hit the per-input time limit, the
   remaining inputs of that extraction candidate are recorded as error "timeout" with skipped=True instead of being run.
   A candidate in that state has already failed >= 10 inputs, so it cannot be fully correct; the unit's verdict and its
   failure classification ("timeout") are unchanged. Only tests_passed of such a candidate may be lower than a full run.
2. evaluate_kit process_one: once an extraction candidate passes all inputs, later candidates are not evaluated.
   The best-candidate rule is max(passed_tests) with a stable sort, so the first full-pass candidate was already the
   winner; full_pass, best_variant and the completed program are unchanged. Only num_variants/variant_results shrink.
Usage: patch_kit_early_stop.py <kit_dir>
"""
import json, sys
from pathlib import Path
kit = Path(sys.argv[1]); S = kit / "scripts"
def patch(p, old, new, n=1):
    t = p.read_text(encoding="utf-8"); c = t.count(old)
    if c != n: raise SystemExit(f"{p.name}: expected {n} of {old[:60]!r}, found {c}")
    p.write_text(t.replace(old, new), encoding="utf-8")
a = S / "52a_extract_gpt54mini_final454.py"
if "CONSECUTIVE_TIMEOUT_STOP" in a.read_text():
    print("already patched", kit.name); sys.exit(0)
patch(a, "def evaluate_variant(solution_path: Path, tests, timeout_seconds: int):\n    passed = 0\n    details = []\n\n    for i, t in enumerate(tests, 1):\n        stdin_text = t.get(\"input\", \"\")\n        expected = t.get(\"expected_output\", \"\")\n\n        stdout, err = run_solution(solution_path, stdin_text, timeout_seconds)\n",
      "CONSECUTIVE_TIMEOUT_STOP = 10  # per-model study: see patch_kit_early_stop.py\n\n\ndef evaluate_variant(solution_path: Path, tests, timeout_seconds: int):\n    passed = 0\n    details = []\n    consecutive_timeouts = 0\n\n    for i, t in enumerate(tests, 1):\n        stdin_text = t.get(\"input\", \"\")\n        expected = t.get(\"expected_output\", \"\")\n\n        if consecutive_timeouts >= CONSECUTIVE_TIMEOUT_STOP:\n            details.append({\"test_index\": i, \"passed\": False, \"error\": \"timeout\", \"skipped\": True,\n                            \"expected_normalized\": normalize_output(expected), \"got_normalized\": \"\"})\n            continue\n        stdout, err = run_solution(solution_path, stdin_text, timeout_seconds)\n        consecutive_timeouts = consecutive_timeouts + 1 if err == \"timeout\" else 0\n")
b = S / "evaluate_kit.py"
patch(b, "        variant_results.append(\n            {\n                \"variant_name\": variant_name,\n                \"syntax_ok\": syntax_ok,\n                \"syntax_error\": syntax_error,\n                \"passed_tests\": passed_tests,\n                \"total_tests\": len(tests),\n                \"solution_path\": str(solution_path),\n                \"fragment_path\": str(fragment_path),\n                \"test_details\": test_details,\n            }\n        )\n",
      "        variant_results.append(\n            {\n                \"variant_name\": variant_name,\n                \"syntax_ok\": syntax_ok,\n                \"syntax_error\": syntax_error,\n                \"passed_tests\": passed_tests,\n                \"total_tests\": len(tests),\n                \"solution_path\": str(solution_path),\n                \"fragment_path\": str(fragment_path),\n                \"test_details\": test_details,\n            }\n        )\n        if syntax_ok and passed_tests == len(tests):\n            break  # per-model study: first full-pass candidate is the winner under the stable max rule\n")
for cfgp in sorted((kit / "configs").glob("*.json")):
    cfg = json.loads(cfgp.read_text(encoding="utf-8"))
    cfg.setdefault("evaluation", {})["early_stop"] = {
        "consecutive_timeout_stop": 10,
        "rule_1": "after 10 consecutive timed-out inputs the remaining inputs of that extraction candidate are recorded as timeouts without being run (candidate already failed; verdict unchanged)",
        "rule_2": "extraction candidates after the first one that passes all 200 inputs are not evaluated (that candidate is the winner under the max-passed stable rule; verdict unchanged)",
        "applied_by": "patch_kit_early_stop.py (per-model study on the 588 benchmark); the common-95 study ran without these stops"}
    cfgp.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
with (kit / "README.md").open("a", encoding="utf-8") as h:
    h.write("\nEvaluator early stops (per-model study, verdict-preserving): 10 consecutive timed-out inputs end a candidate; the first "
            "candidate that passes all 200 inputs ends the candidate loop. See scripts/patch_kit_early_stop.py and configs/*.json evaluation.early_stop.\n")
import shutil; shutil.copy(__file__, S / "patch_kit_early_stop.py")
print("patched", kit.name)
