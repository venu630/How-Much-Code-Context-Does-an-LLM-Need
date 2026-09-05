#!/usr/bin/env python3
"""
STAGE 1 -- construct the atomic Qwen table.

Every number is read from the latest machine-readable artifacts of the
completed experiments. Nothing is transcribed from a paper or a report.

  errors  <- ablation_dataset/rq1_final56_ablation_execution_v1/results/
             ablation_results_long.csv          (per task x category, Qwen)
  tokens  <- ablation_dataset/token_counts_v1/results/
             ablation_token_counts_long.csv     (per task x category, Qwen)

Definitions fixed for the whole experiment
  a task is CORRECT iff it passes 5 of 5 tests
  e_i = 100 * (1 - correct_i / 56)          task-level percentage points
  t_i = sum over the 56 tasks of (baseline_token_count - ablated_token_count)
  token unit = Qwen native code tokens over the visible program text only

Read-only with respect to every existing repository.
No model call, no benchmark execution, no test execution.
"""
import csv, hashlib, json, collections, statistics, sys
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
KIT = DA / "common_solved_kit"
AB = DA / "ablation_dataset"
RQ1 = AB / "rq1_final56_ablation_execution_v1"
TC = AB / "token_counts_v1"
NEW = DA / "qwen_combination_error_calibration"

N_TASKS = 56
MODEL = "qwen3-coder-next:q8_0"
MODEL_LABEL = "Qwen3-Coder-Next Q8_0"

ERR_CSV = RQ1 / "results/ablation_results_long.csv"
TOK_CSV = TC / "results/ablation_token_counts_long.csv"
CFG = RQ1 / "configs/qwen_final56_ablation.json"
TOKCFG = TC / "configs/qwen_tokenizer.json"

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

fail = []
def require(cond, msg):
    if not cond:
        fail.append(msg)
        print("  [FAIL]", msg)
    return cond

# ---- authoritative task population ----------------------------------------
man = [json.loads(l) for l in (KIT / "dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
task_ids = sorted(r["task_id"] for r in man)
require(len(task_ids) == N_TASKS, "kit manifest must hold 56 tasks")
task_set = set(task_ids)

# ---- errors ----------------------------------------------------------------
err = [r for r in csv.DictReader(ERR_CSV.open()) if r["model_family"] == "qwen"]
require(len(err) == 11 * N_TASKS, "expected 616 Qwen error rows, got %d" % len(err))
require(set(r["model_identifier"] for r in err) == {MODEL}, "single Qwen model identifier")
require(set(r["evaluation_target"] for r in err) == {"original benchmark masked.py"},
        "evaluation target must be the original benchmark masked.py")
require(set(r["evaluated_against_ablated_code"].strip().lower() for r in err) == {"false"},
        "never evaluated against ablated code")
require(set(r["total_tests"] for r in err) == {"5"}, "every task scored out of 5 tests")

err_by_cat = collections.defaultdict(list)
for r in err:
    err_by_cat[int(r["category_number"])].append(r)

# ---- tokens ----------------------------------------------------------------
tok = [r for r in csv.DictReader(TOK_CSV.open()) if r["model_family"] == "qwen"]
require(len(tok) == 11 * N_TASKS, "expected 616 Qwen token rows, got %d" % len(tok))
require(set(r["model_identifier"] for r in tok) == {MODEL}, "single Qwen model identifier (tokens)")
require(all(r["count_success"].strip().lower() in ("true", "1") for r in tok), "all token counts succeeded")
require(all(r["negative_token_reduction"].strip().lower() in ("false", "0") for r in tok),
        "no negative token reductions")
tokenizer_mech = set(r["tokenizer_or_counting_mechanism"] for r in tok)
tokenizer_rev = set(r["tokenizer_revision"] for r in tok)
tokenizer_lib = set(r["library_or_api_version"] for r in tok)
require(len(tokenizer_mech) == 1 and len(tokenizer_rev) == 1 and len(tokenizer_lib) == 1,
        "a single tokenizer mechanism/revision/library")

tok_by_cat = collections.defaultdict(list)
for r in tok:
    tok_by_cat[int(r["category_number"])].append(r)

require(set(err_by_cat) == set(tok_by_cat) == set(range(1, 12)), "categories 1..11 in both artifacts")

# ---- per-category assembly -------------------------------------------------
rows = []
for n in range(1, 12):
    ers = err_by_cat[n]
    trs = tok_by_cat[n]
    name_e = set(r["category_name"] for r in ers)
    name_t = set(r["category_name"] for r in trs)
    variant = set(r["ablation_variant"] for r in ers) | set(r["ablation_variant"] for r in trs)
    require(name_e == name_t and len(name_e) == 1, "category %d name agrees across artifacts" % n)
    require(len(variant) == 1, "category %d has one variant label" % n)
    require(set(r["task_id"] for r in ers) == task_set, "category %d error rows cover the 56 kit tasks" % n)
    require(set(r["task_id"] for r in trs) == task_set, "category %d token rows cover the 56 kit tasks" % n)
    require(len(ers) == N_TASKS and len(trs) == N_TASKS, "category %d has exactly 56 rows in each artifact" % n)

    flag = sum(1 for r in ers if r["fully_correct"].strip().lower() in ("true", "1"))
    five = sum(1 for r in ers if int(r["tests_passed"]) == 5)
    require(flag == five, "category %d: fully_correct agrees with tests_passed==5" % n)
    correct = five

    base = sum(int(r["baseline_token_count"]) for r in trs)
    abl = sum(int(r["ablated_token_count"]) for r in trs)
    removed = sum(int(r["tokens_removed"]) for r in trs)
    require(removed == base - abl, "category %d: tokens_removed sums consistently" % n)

    per_task = [int(r["tokens_removed"]) for r in trs]
    e_i = 100.0 * (1 - correct / N_TASKS)
    rows.append(dict(
        category_number=n,
        category_name=name_e.pop(),
        ablation_variant=variant.pop(),
        tasks=N_TASKS,
        correct_of_56=correct,
        failed_of_56=N_TASKS - correct,
        error_pp=round(e_i, 6),
        accuracy_percent=round(100.0 * correct / N_TASKS, 6),
        baseline_tokens=base,
        ablated_tokens=abl,
        tokens_removed=removed,
        token_reduction_percent=round(100.0 * removed / base, 6),
        mean_tokens_removed_per_task=round(removed / N_TASKS, 6),
        median_tokens_removed_per_task=statistics.median(per_task),
        min_tokens_removed_per_task=min(per_task),
        max_tokens_removed_per_task=max(per_task),
        error_source=str(ERR_CSV),
        token_source=str(TOK_CSV),
    ))

bases = set(r["baseline_tokens"] for r in rows)
require(len(bases) == 1, "baseline token total identical across categories: %s" % bases)
BASELINE_TOKENS = rows[0]["baseline_tokens"]

# ---- independent recomputation from the shipped summaries ------------------
summ = {int(r["category_number"]): r for r in csv.DictReader(
    (RQ1 / "results/category_accuracy_summary.csv").open()) if r["model_family"] == "qwen"}
for r in rows:
    s = summ[r["category_number"]]
    require(int(s["correct"]) == r["correct_of_56"],
            "category %d correct matches the shipped summary" % r["category_number"])
    require(abs(float(s["ablation_error_percent"]) - r["error_pp"]) < 0.005,
            "category %d error matches the shipped summary" % r["category_number"])

tsumm = {int(r["category_number"]): r for r in csv.DictReader(
    (TC / "results/category_token_summary.csv").open()) if r["model_family"] == "qwen"}
for r in rows:
    s = tsumm[r["category_number"]]
    require(int(s["total_tokens_removed"]) == r["tokens_removed"],
            "category %d tokens_removed matches the shipped summary" % r["category_number"])

# ---- write -----------------------------------------------------------------
cols = list(rows[0].keys())
out_csv = NEW / "atomic/qwen_atomic_metrics.csv"
with out_csv.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
(NEW / "atomic/qwen_atomic_metrics.json").write_text(json.dumps(rows, indent=2))

cfg = json.loads(CFG.read_text()); tcfg = json.loads(TOKCFG.read_text())
meta = dict(
    experiment="qwen_combination_error_calibration",
    stage="STAGE 1 -- atomic Qwen table",
    generated_at=datetime.now(timezone.utc).isoformat(),
    model_identifier=MODEL,
    model_label=MODEL_LABEL,
    quantization=cfg["quantization"],
    api_endpoint=cfg["api_endpoint"],
    generation_parameters={k: v["sent"] for k, v in cfg["generation_parameters"].items()},
    extractor=cfg["completion_extraction"]["extractor_identity"],
    extractor_source=cfg["completion_extraction"]["extractor_source"],
    evaluator_source=cfg["evaluation"]["evaluator_source"],
    definitions=dict(
        error_unit="task-level percentage points of 5/5 failure",
        correct_task="5 of 5 tests pass",
        error_formula="e_i = 100 * (1 - correct_i / 56)",
        baseline_tasks=N_TASKS,
        qwen_baseline_correct=N_TASKS,
        qwen_baseline_error_pp=0.0,
        error_resolution_pp_per_task=100.0 / N_TASKS,
        token_unit="Qwen native code tokens over the visible program text only",
        token_formula="t_i = sum_tasks(baseline_token_count - ablated_token_count)",
        token_reduction_percent_formula="100 * t_i / baseline_tokens",
        both_absolute_and_percentage_retained=True,
        evaluation_target="original 56-task masked.py; the ablated file is context only",
    ),
    tokenizer=dict(
        identifier=tcfg["identifier"], revision=tcfg["revision"],
        mechanism=list(tokenizer_mech)[0], library=list(tokenizer_lib)[0],
        special_tokens=tcfg["special_tokens"], payload=tcfg["payload"],
    ),
    baseline_tokens_total=BASELINE_TOKENS,
    sources=[
        dict(role="task population", path=str(KIT / "dataset/manifest.jsonl"),
             sha256=sha256(KIT / "dataset/manifest.jsonl")),
        dict(role="Qwen single-category errors", path=str(ERR_CSV), sha256=sha256(ERR_CSV)),
        dict(role="Qwen single-category tokens", path=str(TOK_CSV), sha256=sha256(TOK_CSV)),
        dict(role="Qwen execution config", path=str(CFG), sha256=sha256(CFG)),
        dict(role="Qwen tokenizer config", path=str(TOKCFG), sha256=sha256(TOKCFG)),
    ],
    validation=dict(
        categories=len(rows), tasks_per_category=N_TASKS,
        identical_task_ids_across_all_categories=True,
        single_model=True, single_evaluator=True, single_tokenizer=True,
        cross_checked_against_shipped_summaries=True,
        failures=fail,
    ),
    result="PASS" if not fail else "FAIL",
)
(NEW / "atomic/qwen_atomic_metrics_metadata.json").write_text(json.dumps(meta, indent=2))

# ---- console table ---------------------------------------------------------
print()
hdr = ("%2s %-34s %8s %9s %10s %9s %9s %8s" %
       ("#", "category", "corr/56", "e_i(pp)", "base_tok", "abl_tok", "t_i", "red%"))
print(hdr); print("-" * len(hdr))
for r in rows:
    print("%2d %-34s %5d/56 %9.4f %10d %9d %9d %8.4f" % (
        r["category_number"], r["category_name"], r["correct_of_56"], r["error_pp"],
        r["baseline_tokens"], r["ablated_tokens"], r["tokens_removed"],
        r["token_reduction_percent"]))
print("-" * len(hdr))
print("%2s %-34s %8s %9.4f %10d %9s %9d %8.4f" % (
    "", "SUM over categories", "", sum(r["error_pp"] for r in rows), BASELINE_TOKENS, "",
    sum(r["tokens_removed"] for r in rows),
    100.0 * sum(r["tokens_removed"] for r in rows) / BASELINE_TOKENS))
print()
print("STAGE 1:", meta["result"], " failures:", len(fail))
sys.exit(0 if not fail else 1)
