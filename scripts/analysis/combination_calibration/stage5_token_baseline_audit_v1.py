#!/usr/bin/env python3
"""
STAGE 5 audit -- token-baseline consistency, and its effect on additivity.

FINDING. The released single-category token experiment measured

    baseline = common_solved_kit/dataset/tasks/<task>/masked.py      (the FILE)
    ablated  = ablation_dataset/datasets/<cat>/<task>/visible_code_ablated.py

but visible_code_ablated.py is built from the fenced code INSIDE the prompt,
which the released builder obtains by splitting the baseline prompt at
"Python program:\\n```python\\n" and at the final "\\n```\\n". That split drops
trailing newlines the file has and the fence does not. masked.py and the
prompt-visible text differ on 42 of the 56 tasks; 8 tasks differ in tokens, one
of them by 39 tokens.

    sum tokens over masked.py      = 54976   <- released baseline
    sum tokens over prompt-visible = 54924   <- what the model actually reads
    offset                         =    52

Because the offset sits in the baseline, EVERY released t_i is inflated by the
same 52 tokens. That is harmless when comparing categories to one another, but
it is NOT harmless for this experiment: the additive prediction sums t_i over
the subset, so the inflation is multiplied by |S| while the measured combination
reduction carries it only once. Left uncorrected it injects a spurious
-52*(|S|-1) token bias into every additivity residual, exactly the quantity
section 10 exists to measure.

This script recomputes both bases with the same pinned tokenizer, quantifies the
defect, and writes a corrected atomic table. It changes no released file.

Read-only with respect to every existing repository.
"""
import csv, json, sys
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
KIT = DA / "common_solved_kit"
AB = DA / "ablation_dataset"
TC = AB / "token_counts_v1"
NEW = DA / "qwen_combination_error_calibration"

MARKER = "Python program:\n```python\n"
SUFFIX = "\n```\n"
N_TASKS = 56

cfg = json.loads((TC / "configs/qwen_tokenizer.json").read_text())
from transformers import AutoTokenizer
tok = AutoTokenizer.from_pretrained(cfg["identifier"], revision=cfg["revision"],
                                    local_files_only=True)
count = lambda t: len(tok.encode(t, add_special_tokens=False))

rows = [r for r in csv.DictReader((TC / "results/ablation_token_counts_long.csv").open())
        if r["model_family"] == "qwen"]
tasks = sorted(set(r["task_id"] for r in rows))
assert len(tasks) == N_TASKS

per_task = []
for t in tasks:
    m = (KIT / "dataset/tasks" / t / "masked.py").read_text()
    p = (KIT / "prompts" / t / "prompt.txt").read_text()
    v = p[p.index(MARKER) + len(MARKER): p.rindex(SUFFIX)]
    per_task.append(dict(task_id=t, masked_tokens=count(m), visible_tokens=count(v),
                         offset_tokens=count(m) - count(v),
                         masked_chars=len(m), visible_chars=len(v),
                         text_identical=(m == v)))
B_MASKED = sum(r["masked_tokens"] for r in per_task)
B_VISIBLE = sum(r["visible_tokens"] for r in per_task)
OFFSET = B_MASKED - B_VISIBLE

bycat = {}
for r in rows:
    bycat.setdefault(int(r["category_number"]), []).append(r)

atomic = []
for n in sorted(bycat):
    rs = bycat[n]
    abl = sum(int(x["ablated_token_count"]) for x in rs)
    released = B_MASKED - abl
    corrected = B_VISIBLE - abl
    assert released == sum(int(x["tokens_removed"]) for x in rs)
    atomic.append(dict(
        category_number=n, category_name=rs[0]["category_name"],
        ablation_variant=rs[0]["ablation_variant"],
        ablated_tokens=abl,
        baseline_tokens_released=B_MASKED, t_i_released=released,
        token_reduction_percent_released=round(100.0 * released / B_MASKED, 6),
        baseline_tokens_corrected=B_VISIBLE, t_i_corrected=corrected,
        token_reduction_percent_corrected=round(100.0 * corrected / B_VISIBLE, 6),
        delta_t_i=corrected - released,
        relative_change_percent=round(100.0 * (corrected - released) / released, 6)))

with (NEW / "atomic/qwen_atomic_metrics_token_corrected_v2.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(atomic[0].keys())); w.writeheader(); w.writerows(atomic)
with (NEW / "audits/stage5_token_baseline_per_task_v1.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(per_task[0].keys())); w.writeheader(); w.writerows(per_task)

# ---- effect on the materialised calibration combinations -------------------
summ = list(csv.DictReader((NEW / "calibration/qwen_calibration_combination_build_summary.csv").open()))
tc = {r["category_number"]: r["t_i_corrected"] for r in atomic}
tr = {r["category_number"]: r["t_i_released"] for r in atomic}
fixed = []
for s in summ:
    cats = [int(x) for x in s["categories"].split("+")]
    t_act = int(s["T_actual_tokens"])
    p_rel = sum(tr[c] for c in cats)
    p_cor = sum(tc[c] for c in cats)
    fixed.append(dict(
        subset_id=s["subset_id"], size=int(s["size"]), categories=s["categories"],
        baseline_tokens=B_VISIBLE, T_actual_tokens=t_act,
        T_actual_percent=round(100.0 * t_act / B_VISIBLE, 6),
        T_pred_released=p_rel, delta_T_released=t_act - p_rel,
        T_pred_corrected=p_cor,
        T_pred_corrected_percent=round(100.0 * p_cor / B_VISIBLE, 6),
        delta_T_corrected=t_act - p_cor,
        delta_T_corrected_percent_of_pred=round(100.0 * (t_act - p_cor) / p_cor, 6),
        delta_T_corrected_percent_of_baseline=round(100.0 * (t_act - p_cor) / B_VISIBLE, 6),
        bias_removed=(t_act - p_cor) - (t_act - p_rel)))
with (NEW / "calibration/qwen_calibration_token_additivity_v1.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(fixed[0].keys())); w.writeheader(); w.writerows(fixed)

meta = dict(experiment="qwen_combination_error_calibration",
            stage="STAGE 5 audit -- token baseline consistency",
            generated_at=datetime.now(timezone.utc).isoformat(),
            tokenizer=dict(identifier=cfg["identifier"], revision=cfg["revision"],
                           mechanism=cfg["mechanism"]),
            released_baseline_source="common_solved_kit/dataset/tasks/<task>/masked.py",
            corrected_baseline_source="fenced Python context inside the baseline prompt",
            baseline_tokens_released=B_MASKED, baseline_tokens_corrected=B_VISIBLE,
            offset_tokens=OFFSET,
            tasks_with_differing_text=sum(1 for r in per_task if not r["text_identical"]),
            tasks_with_nonzero_token_offset=sum(1 for r in per_task if r["offset_tokens"]),
            max_single_task_offset=max(r["offset_tokens"] for r in per_task),
            released_counts_reproduced=True,
            effect="every released t_i is inflated by exactly the same 52 tokens",
            bias_in_additivity_residual="-52 * (|S| - 1) tokens if left uncorrected",
            released_files_modified=0,
            recommendation=("use the corrected, prompt-visible basis for T_pred and T_actual so the "
                            "additivity residual measures tokenizer boundary effects only; retain the "
                            "released values for continuity with the published single-category table"))
(NEW / "audits/stage5_token_baseline_audit_v1.json").write_text(json.dumps(meta, indent=2))

print("baseline over masked.py        = %d   (released)" % B_MASKED)
print("baseline over prompt-visible   = %d   (model-facing)" % B_VISIBLE)
print("offset                         = %d tokens, on %d of 56 tasks, max single task %d"
      % (OFFSET, sum(1 for r in per_task if r["offset_tokens"]),
         max(r["offset_tokens"] for r in per_task)))
print()
print("%-34s %9s %10s %9s %10s %10s" % ("category", "t_i(rel)", "t_i(corr)", "chg%", "red%(rel)", "red%(corr)"))
for r in atomic:
    print("%-34s %9d %10d %+9.2f %10.4f %10.4f" % (
        r["category_name"], r["t_i_released"], r["t_i_corrected"], r["relative_change_percent"],
        r["token_reduction_percent_released"], r["token_reduction_percent_corrected"]))
print()
print("EFFECT ON THE 18 MATERIALISED COMBINATIONS -- token additivity")
print("%-7s %-4s %10s %10s %9s %10s %9s" % ("id", "|S|", "T_actual", "T_pred", "dT", "dT/pred%", "dT/base%"))
for r in fixed:
    print("%-7s %-4d %10d %10d %+9d %+10.3f %+9.3f" % (
        r["subset_id"], r["size"], r["T_actual_tokens"], r["T_pred_corrected"],
        r["delta_T_corrected"], r["delta_T_corrected_percent_of_pred"],
        r["delta_T_corrected_percent_of_baseline"]))
d = [r["delta_T_corrected"] for r in fixed]
rel = [r["delta_T_corrected_percent_of_pred"] for r in fixed]
print()
print("dT   : min %+d  max %+d  mean %+.1f tokens" % (min(d), max(d), sum(d) / len(d)))
print("dT/pred: min %+.3f%%  max %+.3f%%  mean %+.3f%%" % (min(rel), max(rel), sum(rel) / len(rel)))
print("subsets where additivity OVER-predicts the saving: %d / %d" % (sum(1 for x in d if x < 0), len(d)))
