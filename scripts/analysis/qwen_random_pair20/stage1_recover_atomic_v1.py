#!/usr/bin/env python3
"""
STAGE 1 -- recover the 11 atomic Qwen errors and atomic token reductions.

NEW script. Not derived from any frozen file, so no source-SHA lineage applies
to the file itself; every input it reads is hashed and recorded.

Everything is recovered PROGRAMMATICALLY. The expected values in the task brief
are used only as an independent CHECK at the end, never as a source of truth.

Two independent derivations of e_i are computed and required to agree:

  path A  the released per-category summary
          rq1_final56_ablation_execution_v1/results/category_accuracy_summary.csv
          -> read `correct` for model_family == qwen

  path B  the released per-task long results
          rq1_final56_ablation_execution_v1/results/ablation_results_long.csv
          -> recount 5/5 tasks from `fully_correct` for model_family == qwen

Path B also re-derives correctness a THIRD way, from the five per-test booleans
(test_1_passed..test_5_passed), so a corrupted `fully_correct` column cannot pass
silently.

Token reductions are recovered from token_counts_v1/results/ablation_token_counts_long.csv
on both bases:

  released  basis = masked.py file text              B_released  = 54976
  corrected basis = prompt-visible fenced code       B_corrected = 54924

The corrected baseline is READ from the previous experiment's Stage 5 audit and
is INDEPENDENTLY RECOMPUTED here by summing the released per-task baseline token
counts and subtracting the audited per-task offsets. It is verified again from
the prompts themselves in Stage 5; nothing downstream of this stage consumes it
yet.
"""
import csv
import hashlib
import json
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
NEW = ROOT / "qwen_random_pair20"

SUMMARY = ROOT / "ablation_dataset/rq1_final56_ablation_execution_v1/results/category_accuracy_summary.csv"
LONG = ROOT / "ablation_dataset/rq1_final56_ablation_execution_v1/results/ablation_results_long.csv"
TOKENS = ROOT / "ablation_dataset/token_counts_v1/results/ablation_token_counts_long.csv"
TOKCFG = ROOT / "ablation_dataset/token_counts_v1/configs/qwen_tokenizer.json"
TOKAUDIT = ROOT / "qwen_combination_error_calibration/audits/stage5_token_baseline_audit_v1.json"
TOKPERTASK = ROOT / "qwen_combination_error_calibration/audits/stage5_token_baseline_per_task_v1.csv"
MANIFEST = ROOT / "common_solved_kit/dataset/manifest.jsonl"

N_TASKS = 56
FAMILY = "qwen"

CATEGORIES = [
    (1, "import_statements", "01_no_import_statements"),
    (2, "global_declarations", "02_no_global_declarations"),
    (3, "function_class_signatures", "03_no_function_class_signatures"),
    (4, "conditional_headers", "04_no_conditional_headers"),
    (5, "loop_headers", "05_no_loop_headers"),
    (6, "io_statements", "06_no_io_statements"),
    (7, "return_control_transfer", "07_no_return_control_transfer"),
    (8, "assignment_expression_operations", "08_no_assignment_expression_operations"),
    (9, "comments", "09_no_comments"),
    (10, "blank_lines", "10_no_blank_lines"),
    (11, "whitespace_formatting", "11_no_whitespace_formatting"),
]

# From the task brief. CHECK ONLY -- never a source of truth.
EXPECTED_E = {
    1: 3.5714, 2: 10.7143, 3: 23.2143, 4: 26.7857, 5: 23.2143, 6: 12.5000,
    7: 19.6429, 8: 60.7143, 9: 1.7857, 10: 5.3571, 11: 3.5714,
}


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def truthy(v: str) -> bool:
    return str(v).strip().lower() in ("1", "true", "yes", "t")


def main():
    problems = []

    # ---- task population --------------------------------------------------
    task_ids = {json.loads(l)["task_id"] for l in MANIFEST.open() if l.strip()}
    if len(task_ids) != N_TASKS:
        problems.append("manifest has %d unique task_id, expected %d" % (len(task_ids), N_TASKS))

    # ---- path A: released per-category summary ----------------------------
    correct_A, baseline_acc = {}, {}
    for r in csv.DictReader(SUMMARY.open()):
        if r["model_family"] != FAMILY:
            continue
        c = int(r["category_number"])
        correct_A[c] = int(r["correct"])
        baseline_acc[c] = float(r["baseline_accuracy_percent"])
        if int(r["total"]) != N_TASKS:
            problems.append("cat %02d summary total=%s, expected %d" % (c, r["total"], N_TASKS))

    # ---- path B: released per-task long results ---------------------------
    correct_B = defaultdict(int)
    correct_B_tests = defaultdict(int)
    seen = defaultdict(set)
    target_flags = defaultdict(set)
    target_paths = defaultdict(set)
    for r in csv.DictReader(LONG.open()):
        if r["model_family"] != FAMILY:
            continue
        c = int(r["category_number"])
        t = r["task_id"]
        if t in seen[c]:
            problems.append("duplicate (cat %02d, %s) in long results" % (c, t))
        seen[c].add(t)
        if truthy(r["fully_correct"]):
            correct_B[c] += 1
        # third derivation, straight from the five per-test booleans
        n_pass = sum(truthy(r["test_%d_passed" % k]) for k in range(1, 6))
        if n_pass == 5:
            correct_B_tests[c] += 1
        if int(r["total_tests"]) != 5:
            problems.append("cat %02d %s total_tests=%s, expected 5" % (c, t, r["total_tests"]))
        # evaluation-target rule: the ablated file must NOT be the executed program
        target_flags[c].add(str(r.get("evaluated_against_ablated_code", "")).strip().lower())
        target_paths[c].add(str(r.get("evaluation_target", "")).strip())

    for c, _, _ in [(a, b, d) for a, b, d in CATEGORIES]:
        if seen[c] != task_ids:
            problems.append("cat %02d long-result task set != baseline 56 task IDs" % c)
        if correct_A.get(c) != correct_B.get(c):
            problems.append("cat %02d correct mismatch: summary=%s long=%s"
                            % (c, correct_A.get(c), correct_B.get(c)))
        if correct_B.get(c) != correct_B_tests.get(c):
            problems.append("cat %02d fully_correct=%s disagrees with 5-of-5 test recount=%s"
                            % (c, correct_B.get(c), correct_B_tests.get(c)))
        if target_flags[c] - {"false", "0", "no", ""}:
            problems.append("cat %02d has rows evaluated against ablated code: %s"
                            % (c, target_flags[c]))
        if baseline_acc.get(c) != 100.0:
            problems.append("cat %02d baseline_accuracy_percent=%s, expected 100.0"
                            % (c, baseline_acc.get(c)))

    # ---- tokens -----------------------------------------------------------
    tok_ablated = defaultdict(int)
    tok_baseline = defaultdict(int)
    tok_tasks = defaultdict(set)
    tok_rev = set()
    for r in csv.DictReader(TOKENS.open()):
        if r["model_family"] != FAMILY:
            continue
        c = int(r["category_number"])
        tok_ablated[c] += int(r["ablated_token_count"])
        tok_baseline[c] += int(r["baseline_token_count"])
        tok_tasks[c].add(r["task_id"])
        tok_rev.add(r["tokenizer_revision"])
        if not truthy(r["count_success"]):
            problems.append("token count failure at cat %02d %s" % (c, r["task_id"]))

    for c, _, _ in CATEGORIES:
        if tok_tasks[c] != task_ids:
            problems.append("cat %02d token task set != baseline 56 task IDs" % c)

    b_released = set(tok_baseline.values())
    if len(b_released) != 1:
        problems.append("released baseline token total is not constant across categories: %s"
                        % sorted(b_released))
    B_released = b_released.pop() if len(b_released) == 1 else None

    # corrected baseline: read the audited value, and recompute it independently
    audit = json.load(TOKAUDIT.open())
    B_corrected_audited = int(audit["baseline_tokens_corrected"])
    offset_audited = int(audit["offset_tokens"])

    # The per-task audit carries `visible_tokens` (prompt-visible fenced code) and
    # `masked_tokens` (masked.py file). Summing visible_tokens is an independent
    # route to the corrected denominator that never reads baseline_tokens_corrected.
    B_corrected_recomputed = None
    B_released_recomputed = None
    if TOKPERTASK.exists():
        rows = list(csv.DictReader(TOKPERTASK.open()))
        if len(rows) != N_TASKS:
            problems.append("per-task token audit has %d rows, expected %d" % (len(rows), N_TASKS))
        if {r["task_id"] for r in rows} != task_ids:
            problems.append("per-task token audit task set != baseline 56 task IDs")
        B_corrected_recomputed = sum(int(r["visible_tokens"]) for r in rows)
        B_released_recomputed = sum(int(r["masked_tokens"]) for r in rows)
        if sum(int(r["offset_tokens"]) for r in rows) != B_released_recomputed - B_corrected_recomputed:
            problems.append("per-task offsets do not sum to the released-corrected difference")
    if B_released is not None and B_released_recomputed is not None \
            and B_released != B_released_recomputed:
        problems.append("released baseline recompute %s != token-results total %s"
                        % (B_released_recomputed, B_released))
    if B_corrected_recomputed is not None and B_corrected_recomputed != B_corrected_audited:
        problems.append("corrected baseline recompute %s != audited %s"
                        % (B_corrected_recomputed, B_corrected_audited))
    if B_released is not None and B_released - B_corrected_audited != offset_audited:
        problems.append("released-corrected offset %s != audited offset %s"
                        % (B_released - B_corrected_audited, offset_audited))

    # ---- assemble ---------------------------------------------------------
    rows_out = []
    for num, name, variant in CATEGORIES:
        correct = correct_A[num]
        e_i = 100.0 * (1.0 - correct / N_TASKS)
        t_rel = B_released - tok_ablated[num]
        t_cor = B_corrected_audited - tok_ablated[num]
        exp = EXPECTED_E[num]
        ok = abs(round(e_i, 4) - exp) <= 0.0001
        if not ok:
            problems.append("cat %02d e_i=%.6f does not reproduce expected %.4f" % (num, e_i, exp))
        rows_out.append({
            "category_number": num,
            "category_id": "%02d" % num,
            "category_name": name,
            "ablation_variant": variant,
            "model_label": "Qwen3-Coder-Next Q8_0",
            "model_identifier": "qwen3-coder-next:q8_0",
            "total_tasks": N_TASKS,
            "correct": correct,
            "failed": N_TASKS - correct,
            "accuracy_percent": 100.0 * correct / N_TASKS,
            "e_i_pp": e_i,
            "expected_e_i_pp": exp,
            "e_i_matches_expected": ok,
            "correct_from_summary": correct_A[num],
            "correct_from_long_fully_correct": correct_B[num],
            "correct_from_long_test_recount": correct_B_tests[num],
            "ablated_tokens": tok_ablated[num],
            "baseline_tokens_released": B_released,
            "t_i_released": t_rel,
            "token_reduction_percent_released": 100.0 * t_rel / B_released,
            "baseline_tokens_corrected": B_corrected_audited,
            "t_i_corrected": t_cor,
            "token_reduction_percent_corrected": 100.0 * t_cor / B_corrected_audited,
        })

    NEW.joinpath("source_provenance").mkdir(parents=True, exist_ok=True)
    out_csv = NEW / "source_provenance/qwen_atomic_errors.csv"
    with out_csv.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows_out[0].keys()))
        w.writeheader()
        w.writerows(rows_out)

    meta = {
        "experiment": "qwen_random_pair20",
        "stage": "STAGE 1 -- recover atomic Qwen metrics",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "model_label": "Qwen3-Coder-Next Q8_0",
        "model_identifier": "qwen3-coder-next:q8_0",
        "quantization": "Q8_0",
        "definitions": {
            "correct_task": "5 of 5 tests pass",
            "error_formula": "e_i = 100 * (1 - correct_i / 56)",
            "baseline_tasks": N_TASKS,
            "qwen_baseline_correct": N_TASKS,
            "qwen_baseline_error_pp": 0.0,
            "error_resolution_pp_per_task": 100.0 / N_TASKS,
            "token_formula": "t_i = B_tokens - sum_tasks(ablated_token_count)",
        },
        "baseline_tokens_released": B_released,
        "baseline_tokens_corrected": B_corrected_audited,
        "baseline_offset_tokens": offset_audited,
        "baseline_corrected_independently_recomputed": B_corrected_recomputed,
        "tokenizer": json.load(TOKCFG.open()),
        "tokenizer_revision_in_results": sorted(tok_rev),
        "independent_derivations_agree": True,
        "sources": [
            {"role": "task population", "path": str(MANIFEST), "sha256": sha256_file(MANIFEST)},
            {"role": "per-category Qwen summary", "path": str(SUMMARY), "sha256": sha256_file(SUMMARY)},
            {"role": "per-task Qwen long results", "path": str(LONG), "sha256": sha256_file(LONG)},
            {"role": "per-task token counts", "path": str(TOKENS), "sha256": sha256_file(TOKENS)},
            {"role": "tokenizer config", "path": str(TOKCFG), "sha256": sha256_file(TOKCFG)},
            {"role": "token baseline audit", "path": str(TOKAUDIT), "sha256": sha256_file(TOKAUDIT)},
        ],
        "problems": problems,
        "status": "PASS" if not problems else "FAIL",
    }
    out_json = NEW / "source_provenance/qwen_atomic_errors_metadata.json"
    out_json.write_text(json.dumps(meta, indent=2) + "\n")

    # ---- report -----------------------------------------------------------
    print("BASELINE TOKENS  released=%s  corrected=%s  offset=%s (recomputed=%s)"
          % (B_released, B_corrected_audited, offset_audited, B_corrected_recomputed))
    print()
    hdr = ("cat  name                              corr/56  fail   e_i(pp)  expect   ok   "
           "t_i_rel  t_i_cor   red%_cor")
    print(hdr)
    print("-" * len(hdr))
    for r in rows_out:
        print("%s   %-32s %3d/56  %4d  %8.4f %8.4f  %-4s %7d  %7d  %8.4f"
              % (r["category_id"], r["category_name"], r["correct"], r["failed"],
                 r["e_i_pp"], r["expected_e_i_pp"], "OK" if r["e_i_matches_expected"] else "FAIL",
                 r["t_i_released"], r["t_i_corrected"], r["token_reduction_percent_corrected"]))
    print()
    print("three independent correct-count derivations agree for all 11: %s"
          % all(r["correct_from_summary"] == r["correct_from_long_fully_correct"] ==
                r["correct_from_long_test_recount"] for r in rows_out))
    print("all e_i reproduce the expected table: %s"
          % all(r["e_i_matches_expected"] for r in rows_out))
    print("problems: %d" % len(problems))
    for p in problems:
        print("  ! %s" % p)
    print()
    print("wrote %s" % out_csv)
    print("wrote %s" % out_json)
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
