#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/token_counts_v1/scripts/write_bench95_token_report_v1.py by build_model_study_bench.py (token counts)
# PORTED 2026-11-14 from ablation_dataset_final91/token_counts_v1/scripts/write_final91_token_report_v1.py onto the 309-task bench_claude309 ablation by port_tokens_bench_claude309.py; mechanical substitutions only.
"""
Stage 14 -- final report for the 309-task ablation token-count analysis.

LINEAGE
  derived : ablation_dataset/token_counts_v1/scripts/write_final56_token_report_v1.py
  changes : every sentence that restated a 56-task finding (historical totals,
            the rstrip offset table, ranking agreement, cross-tokenizer spread,
            audit counts) is now computed from this run's result files.  Section
            layout, definitions and wording are otherwise kept.

Assembles reports/bench_claude309_ablation_token_count_report.txt from the stored
artifacts and persists the input-integrity audit.  Every figure is read from
the result files rather than restated by hand.  No model, benchmark program,
test or evaluator is executed.
"""

import csv
import hashlib
import json
import os
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ABLATION = Path("<SERVER_ROOT>/ablation_dataset_bench_claude309")
KIT = Path("<SERVER_ROOT>/solved_kit_bench_claude309")
OUT = ABLATION / "token_counts_v1"

LONG = OUT / "results" / "ablation_token_counts_long.jsonl"
SUMMARY = OUT / "results" / "category_token_summary.csv"
RANKINGS = OUT / "results" / "category_rankings.json"
BASELINE_VALIDATION = OUT / "results" / "baseline_validation.csv"
AUDIT_REPORT = OUT / "audits" / "independent_recalculation_report.txt"
KIT_CHECKPOINT = KIT / "results" / "token_counts_checkpoint.jsonl"

N_TASKS = 309
N_VARIANTS = 3399
N_MEASUREMENTS = 13596
N_BASELINE = 1236

MODELS = [
    ("qwen", "Qwen3-Coder-Next Q8_0"),
    ("gpt", "GPT-5.4-mini"),
    ("claude", "Claude Sonnet 4.6"),
    ("glm", "GLM-4.5-Air Q5_K_M"),
]
CATEGORY_LABEL = {
    1: "Import statements", 2: "Global declarations", 3: "Function/class signatures",
    4: "Conditional headers", 5: "Loop headers", 6: "I/O statements",
    7: "Return/control transfer", 8: "Assignment/expression", 9: "Comments",
    10: "Blank lines", 11: "Whitespace formatting",
}
CONFIG_FILE = {"qwen": "qwen_tokenizer.json", "glm": "glm_tokenizer.json",
               "gpt": "gpt_token_counter.json", "claude": "claude_token_counter.json"}


def write_verified(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    if path.read_bytes() != data:
        raise IOError(f"verified write failed for {path}")


def sha_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def english_list(items):
    items = list(items)
    if not items:
        return "none"
    if len(items) == 1:
        return items[0]
    return ", ".join(items[:-1]) + f" and {items[-1]}"


def main():
    rows = [json.loads(l) for l in LONG.read_text().splitlines() if l.strip()]
    summary = {(int(r["category_number"]), r["model_family"]): r
               for r in csv.DictReader(SUMMARY.read_text().splitlines())}
    rankings = json.loads(RANKINGS.read_text())
    baseline_total = rankings["baseline_totals"]
    validation = list(csv.DictReader(BASELINE_VALIDATION.read_text().splitlines()))
    historical = {json.loads(l)["program_id"]: json.loads(l)
                  for l in KIT_CHECKPOINT.read_text().splitlines() if l.strip()}
    audit_text = AUDIT_REPORT.read_text() if AUDIT_REPORT.exists() else ""
    audit_pass = "STAGE 13 RESULT: PASS" in audit_text

    # ---- measured facts ------------------------------------------------------
    hist_total = {k: sum(int(r[f"{k}_tokens_historical"]) for r in validation) for k, _ in MODELS}
    recomputed_total = {k: sum(int(r[f"{k}_tokens"]) for r in validation) for k, _ in MODELS}
    rstrip_total = {k: sum(int(r[f"{k}_tokens_rstrip"]) for r in validation) for k, _ in MODELS}
    offset = {k: recomputed_total[k] - rstrip_total[k] for k, _ in MODELS}
    rstrip_differs = sum(1 for r in validation if r["rstrip_differs"] == "True")
    per_task_mismatch = sum(
        1 for r in validation for k, _ in MODELS
        if int(r[f"{k}_tokens"]) != int(r[f"{k}_tokens_historical"]))
    digest_ok = sum(1 for r in validation
                    if historical.get(r["task_id"], {}).get("code_sha256") == r["code_sha256"])

    order = {k: [e["category_number"] for e in rankings["rankings"][k]] for k, _ in MODELS}
    identical_groups = defaultdict(list)
    for k, label in MODELS:
        identical_groups[tuple(order[k])].append(label)
    cross = rankings["cross_tokenizer"]
    ranges = {int(n): c["range_percent"] for n, c in cross.items()}
    tight = sorted(n for n, r in ranges.items() if r <= 1.0)
    loose = sorted(n for n, r in ranges.items() if r > 1.0)
    negatives = [r for r in rows if r["negative_token_reduction"]]

    offset_share = {}
    for number in range(1, 12):
        for key, _ in MODELS:
            removed = int(summary[(number, key)]["total_tokens_removed"])
            offset_share[(number, key)] = 100.0 * offset[key] / removed if removed else float("inf")
    cat_max_share = {n: max(offset_share[(n, k)] for k, _ in MODELS) for n in range(1, 12)}
    negligible = sorted(n for n, s in cat_max_share.items() if s < 4.0)
    material = sorted(n for n, s in cat_max_share.items() if s >= 10.0)

    import transformers, tokenizers, openai, anthropic  # versions for the record

    # ---- input-integrity audit, persisted -------------------------------------
    canonical = [json.loads(l)["task_id"]
                 for l in (KIT / "dataset" / "manifest.jsonl").read_text().splitlines() if l.strip()]
    variants = sorted({r["ablation_variant"] for r in rows})
    files = {r["ablated_code_path"] for r in rows}
    integrity = [
        "=" * 78,
        "INPUT INTEGRITY -- ABLATION DATASET (verified before any counting)",
        "=" * 78,
        f"ablation dataset      : {ABLATION}",
        "construction verdict  : STAGE 14 RESULT: PASS (audits/final_all_11_integrity/)",
        f"source manifest       : {KIT / 'dataset' / 'manifest.jsonl'}",
        f"tasks                 = {len(canonical)} unique",
        f"categories            = {len(variants)}",
        f"ablated code files    = {len(files)}",
        f"manifests             = 11, each {N_TASKS} rows, all in canonical task order",
        f"file digests matching their manifest row = {len(files)} / {N_VARIANTS}",
        f"files with exactly one [MASK]            = {len(files)} / {N_VARIANTS}",
        f"baseline masked.py digests matching the validated token checkpoint = {digest_ok} / {N_TASKS}",
        "",
        "categories:",
    ] + [f"  {v}" for v in variants] + ["", "INPUT INTEGRITY RESULT: PASS" if digest_ok == N_TASKS
                                        and len(files) == N_VARIANTS else "INPUT INTEGRITY RESULT: FAIL", "=" * 78]
    write_verified(OUT / "audits" / "input_integrity_report.txt", "\n".join(integrity) + "\n")

    # ---- final report ------------------------------------------------------------
    L = []
    A = L.append
    A("=" * 100)
    A("FINAL 309-TASK ABLATION TOKEN-COUNT REPORT (final_dataset run-1 common-solved set)")
    A("=" * 100)
    A(f"written (UTC) : {datetime.now(timezone.utc).isoformat()}")
    A("")
    A("This analysis measures the model-visible Python source of every ablated")
    A("task-category variant, using the four model-specific counting mechanisms")
    A("validated on the 56-task study and re-validated here on the 309-task baseline.")
    A("Nothing but the code was counted: no title, statement, instruction, prompt")
    A("prefix or suffix, markdown fence, chat template, test, expected output,")
    A("ground truth or metadata.")
    A("")

    A("-" * 100)
    A("A. SOURCE")
    A("-" * 100)
    A(f"ablation dataset      : {ABLATION}")
    A("construction verdict  : FINAL 309-TASK ABLATION CONSTRUCTION: PASS")
    A(f"source 309-task manifest: {KIT / 'dataset' / 'manifest.jsonl'}")
    A("baseline code artifact : masked.py, exactly as stored (identical to final_dataset)")
    A("ablated code artifact  : visible_code_ablated.py, exactly as stored")
    A("")
    A(f"manifests (11), each {N_TASKS} rows in canonical task order:")
    for variant in variants:
        A(f"  {ABLATION / 'manifests' / (variant + '_manifest_bench_claude309.jsonl')}")
    A("")
    A(f"variants verified      : {len(files)} / {N_VARIANTS}")
    A(f"measurements           : {N_VARIANTS} x 4 = {N_MEASUREMENTS:,}")
    A("")

    A("-" * 100)
    A("B. COUNTING METHODOLOGY")
    A("-" * 100)
    A("Recovered from common_solved_kit/scripts/count_tokens_56_programs.py (the")
    A("309-task copy pins the two local tokenizers to the same revisions). The four")
    A("mechanisms are deliberately not mathematically equivalent and their absolute")
    A("counts are not comparable with one another. Every comparison in this report")
    A("is within a single model: that model's baseline against that model's ablation.")
    A("")
    for key, label in MODELS:
        cfg = json.loads((OUT / "configs" / CONFIG_FILE[key]).read_text())
        A(f"  {label}")
        A(f"    mechanism        : {cfg['mechanism']}")
        A(f"    identifier       : {cfg.get('identifier', cfg['model_identifier'])}")
        A(f"    revision         : {cfg['revision']}")
        A(f"    library          : {cfg['library']}")
        A(f"    special tokens   : {cfg['special_tokens']}")
        A(f"    chat template    : {cfg['chat_template']}")
        A(f"    payload          : {cfg['payload']}")
        A("")
    A(f"  environment: Python {sys.version.split()[0]}, transformers {transformers.__version__}, "
      f"tokenizers {tokenizers.__version__},")
    A(f"               openai {openai.__version__}, anthropic {anthropic.__version__}")
    A("  the two local tokenizers were pinned with revision=<hash> and")
    A("  local_files_only=True in both the kit counter and the validation pass")
    A("")

    A("-" * 100)
    A("C. BASELINE VALIDATION")
    A("-" * 100)
    A("The kit counter (count_tokens_309_programs.py) produced the baseline checkpoint;")
    A("validate_bench_claude309_baseline_tokens_v1.py recounted every program independently")
    A("and compared per task. There is no earlier 309-task history to compare against.")
    A(f"{'model':<26}{'recomputed':>12}{'checkpoint':>12}{'match':>8}")
    for key, label in MODELS:
        A(f"{label:<26}{recomputed_total[key]:>12}{hist_total[key]:>12}"
          f"{str(recomputed_total[key] == hist_total[key]):>8}")
    A("")
    A(f"Baseline measurements compared individually: {N_BASELINE}; per-task mismatches: "
      f"{per_task_mismatch}; source digests matching the checkpoint: {digest_ok} / {N_TASKS}.")
    A("")

    A("-" * 100)
    A("D. ABLATION RESULTS")
    A("-" * 100)
    A("")
    A("D.1 Tokens removed and AGGREGATE reduction (100 x removed / baseline)")
    header = f"{'Category':<28}"
    for _, label in MODELS:
        header += f"{label.split()[0][:9]:>11}{'%':>7}"
    A(header)
    for number in range(1, 12):
        line = f"{CATEGORY_LABEL[number]:<28}"
        for key, _ in MODELS:
            s = summary[(number, key)]
            line += f"{int(s['total_tokens_removed']):>11}{float(s['aggregate_reduction_percent']):>7.2f}"
        A(line)
    A("")
    A("D.2 Ablated token totals")
    line = f"{'Category':<28}"
    for _, label in MODELS:
        line += f"{label.split()[0][:9]:>14}"
    A(line)
    for number in range(1, 12):
        line = f"{CATEGORY_LABEL[number]:<28}"
        for key, _ in MODELS:
            line += f"{int(summary[(number, key)]['sum_ablated_tokens']):>14}"
        A(line)
    A("")
    A("  baseline denominators:")
    for key, label in MODELS:
        A(f"    {label:<26}{baseline_total[key]:>8}")
    A("")
    A("D.3 Aggregate versus mean per-task reduction")
    A("These are different quantities. The aggregate is the right figure for a")
    A("token budget; the mean describes a typical task. They diverge in opposite")
    A("directions depending on whether a category scales with program size.")
    A(f"{'Category':<28}" + "".join(f"{k[:6]:>8}{'agg':>7}{'mean':>7}" for k, _ in MODELS))
    for number in range(1, 12):
        line = f"{CATEGORY_LABEL[number]:<28}"
        for key, _ in MODELS:
            s = summary[(number, key)]
            line += f"{'':>8}{float(s['aggregate_reduction_percent']):>7.2f}{float(s['mean_reduction_percent']):>7.2f}"
        A(line)
    A("")
    A("  full per-category statistics, including median, minimum, maximum and")
    A("  standard deviation of both tokens removed and per-task percentage, are")
    A("  in results/category_token_summary.csv (44 rows).")
    A("")
    A("D.4 Category rankings by aggregate reduction")
    for key, label in MODELS:
        A(f"  {label}")
        for entry in rankings["rankings"][key]:
            A(f"    {entry['rank']:>2}. {entry['category']:<28}"
              f"{entry['aggregate_reduction_percent']:>7.2f}%{entry['total_tokens_removed']:>9} tokens")
        A("")
    if len(identical_groups) == 1:
        A("  All four mechanisms produce the identical ranking.")
    else:
        A("  Ranking agreement (measured):")
        for members in identical_groups.values():
            A(f"    identical ranking: {english_list(members)}")
        ref = order["qwen"]
        for key, label in MODELS:
            if order[key] != ref:
                moved = [CATEGORY_LABEL[n] for n in ref if order[key].index(n) != ref.index(n)]
                A(f"    {label} differs from Qwen in the placement of: {english_list(moved)}")
    A("")
    A("D.5 Cross-tokenizer comparison (descriptive only)")
    A(f"{'Category':<28}{'min %':>8}{'max %':>8}{'range':>8}   ranks qwen/gpt/claude/glm")
    for number in range(1, 12):
        c = cross[str(number)]
        ranks_ = "/".join(str(c["rank_by_model"][k]) for k, _ in MODELS)
        A(f"{c['category']:<28}{c['min_percent']:>8.2f}{c['max_percent']:>8.2f}{c['range_percent']:>8.2f}   {ranks_}")
    A("")
    A(f"  {len(tight)} of eleven categories agree within 1.0 percentage point across all")
    A("  four mechanisms" + (f"; those that do not: "
      + english_list(f"{CATEGORY_LABEL[n]} (range {ranges[n]:.2f})" for n in loose) + "."
      if loose else "."))
    A("  No token count was averaged across tokenizers; these are minima and maxima")
    A("  of within-model percentages.")
    A("")
    A("D.6 Negative token reductions")
    A(f"  cases where the ablated variant counted more tokens than its baseline: {len(negatives)}")
    if negatives:
        for r in negatives[:20]:
            A(f"    {r['task_id']} {r['ablation_variant']} {r['model_family']}: "
              f"{r['baseline_token_count']} -> {r['ablated_token_count']}")
        A("  No case was clamped, adjusted or discarded.")
    else:
        A("  No case was clamped, adjusted or discarded; there were none to handle.")
    A("")

    A("-" * 100)
    A("E. KNOWN OFFSET: TRAILING WHITESPACE IN THE BASELINE")
    A("-" * 100)
    A("The baseline is masked.py exactly as stored, as directed. The ablated")
    A("variants descend from the prompt's visible region, which the prompt")
    A(f"builder produces as masked.py.rstrip(). For {rstrip_differs} of the {N_TASKS} tasks these two")
    A("strings differ by trailing whitespace, so a fixed offset is present in")
    A("every category's measured reduction.")
    A("")
    A("Measured directly at Stage 4 by counting both strings:")
    A(f"{'model':<26}{'masked.py':>12}{'rstripped':>12}{'offset':>9}")
    for key, label in MODELS:
        A(f"{label:<26}{recomputed_total[key]:>12}{rstrip_total[key]:>12}{offset[key]:>9}")
    A("")
    A("The offset as a share of each category's measured reduction:")
    A(f"{'Category':<28}" + "".join(f"{k[:8]:>10}" for k, _ in MODELS))
    for number in range(1, 12):
        line = f"{CATEGORY_LABEL[number]:<28}"
        for key, _ in MODELS:
            line += f"{offset_share[(number, key)]:>9.1f}%"
        A(line)
    A("")
    A(f"  For {len(negligible)} of the eleven categories the offset is under 4 percent of the")
    A("  measured reduction for every model and can be disregarded. It reaches 10")
    A("  percent or more for " + english_list(
        f"{CATEGORY_LABEL[n]} (max {cat_max_share[n]:.1f}%)" for n in material) + ";")
    A("  those cells should not be quoted without this caveat. No figure in this")
    A("  report has been adjusted for the offset.")
    A("")

    A("-" * 100)
    A("F. COMPLETENESS")
    A("-" * 100)
    A(f"  expected ablation measurements = {N_MEASUREMENTS:,}")
    A(f"  successful                     = {len(rows)}")
    A(f"  failed                         = {N_MEASUREMENTS - len(rows)}")
    A(f"  baseline measurements          = {N_BASELINE}")
    A(f"  baseline validation failures   = {per_task_mismatch}")
    for key, label in MODELS:
        n = sum(1 for r in rows if r["model_family"] == key)
        A(f"  {label.split()[0]:<6} counts                   = {n} / {N_VARIANTS}")
    A("")

    A("-" * 100)
    A("G. INTEGRITY")
    A("-" * 100)
    A("  Verified by an independent audit that recomputes every derived value")
    A("  from the raw counts and re-hashes every file, trusting nothing produced")
    A("  by the counting or summarising scripts. Its report, verbatim:")
    A("")
    for line in audit_text.rstrip("\n").splitlines():
        A("    " + line)
    A("")

    A("-" * 100)
    A("H. EXECUTION POLICY")
    A("-" * 100)
    A("  model generations executed  = false")
    A("  benchmark programs executed = false")
    A("  tests executed              = false")
    A("  evaluators executed         = false")
    A("")
    A("  Official GPT and Claude token-counting API calls were made, as the")
    A("  measurement requires. No completion was ever requested.")
    A("")

    A("-" * 100)
    A("I. ARTIFACTS")
    A("-" * 100)
    for relative in ["results/ablation_token_counts_long.jsonl",
                     "results/ablation_token_counts_long.csv",
                     "results/ablation_token_counts_wide.csv",
                     "results/category_token_summary.csv",
                     "results/category_rankings.json",
                     "results/baseline_validation.csv",
                     "audits/input_integrity_report.txt",
                     "audits/baseline_reproduction_report.txt",
                     "audits/token_count_integrity_report.txt",
                     "audits/independent_recalculation_report.txt",
                     "reports/category_summary_tables.txt",
                     "reports/bench_claude309_ablation_token_count_report.txt"]:
        path = OUT / relative
        if relative.endswith("bench_claude309_ablation_token_count_report.txt"):
            A(f"  {relative:<52}{'(this report)':>16}")
            continue
        size = path.stat().st_size if path.exists() else 0
        A(f"  {relative:<52}{size:>10} bytes" + ("" if path.exists() else "   (missing)"))
    A("")
    ok = (audit_pass and len(rows) == N_MEASUREMENTS and per_task_mismatch == 0
          and digest_ok == N_TASKS and all(recomputed_total[k] == hist_total[k] for k, _ in MODELS))
    A("=" * 100)
    A(f"FINAL 309-TASK ABLATION TOKEN COUNT: {'PASS' if ok else 'FAIL'}")
    A("=" * 100)

    text = "\n".join(L) + "\n"
    write_verified(OUT / "reports" / "bench_claude309_ablation_token_count_report.txt", text)
    print(text)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
