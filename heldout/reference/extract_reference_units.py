#!/usr/bin/env python3
"""Compact per-unit verdicts of the FINISHED studies that the held-out validation reuses (read-only): the per-model single-category
ablation (Section 2.2) on every task, and the per-model empirical study (Section 5.2) sets. Also per-task token counts: baseline and
single-category ablated tokens (token_counts_v1 long csv) and the Section 5.2 ablated token checkpoints. Writes reference_units.csv,
reference_tokens.csv into heldout_reference_v1/."""
import csv, json, glob, os
C = "<SERVER_ROOT>"
OUT = f"{C}/heldout_reference_v1"
DS = {"qwen": "qwen205", "claude": "claude309", "gpt": "gpt200", "glm": "glm161"}
common = {json.loads(l)["task_id"] for l in open(f"{C}/common_solved_kit_bench95/dataset/manifest.jsonl") if l.strip()}
with open(f"{OUT}/reference_units.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["study", "fam", "set", "task", "heldout", "correct", "final_class", "tests_passed"])
    for fam, ds in DS.items():
        for f in sorted(glob.glob(f"{C}/ablation_dataset_bench_{ds}/rq1_bench_{ds}_ablation_execution_v1/evaluation/{fam}/*/results.jsonl")):
            v = os.path.basename(os.path.dirname(f))
            for l in open(f):
                r = json.loads(l); w.writerow(["ablation_2.2", fam, "sub-" + v[:2], r["task_id"], int(r["task_id"] not in common), int(bool(r["fully_correct"])), r.get("failure_classification") or ("correct" if r["fully_correct"] else "?"), r.get("tests_passed")])
        for f in sorted(glob.glob(f"{C}/empirical_bench_{ds}_v1/evaluation/{fam}/*/results.jsonl")):
            s = os.path.basename(os.path.dirname(f))
            for l in open(f):
                r = json.loads(l); w.writerow(["empirical_5.2", fam, s, r["task_id"], int(r["task_id"] not in common), int(bool(r["fully_correct"])), r.get("failure_classification") or ("correct" if r["fully_correct"] else "?"), r.get("tests_passed")])
with open(f"{OUT}/reference_tokens.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["source", "fam", "set", "task", "heldout", "baseline_tokens", "ablated_tokens"])
    for fam, ds in DS.items():
        for r in csv.DictReader(open(f"{C}/ablation_dataset_bench_{ds}/token_counts_v1/results/ablation_token_counts_long.csv")):
            if r["model_family"] != fam or r["count_success"] != "True": continue
            w.writerow(["ablation_2.2", fam, "sub-" + r["ablation_variant"][:2], r["task_id"], int(r["task_id"] not in common), r["baseline_token_count"], r["ablated_token_count"]])
        bv = {r["task_id"]: r[f"{fam}_tokens"] for r in csv.DictReader(open(f"{C}/ablation_dataset_bench_{ds}/token_counts_v1/results/baseline_validation.csv"))}
        for l in open(f"{C}/empirical_bench_{ds}_v1/token_counts/ablated_token_checkpoint.jsonl"):
            if not l.strip(): continue
            r = json.loads(l)
            if r["model_family"] == fam: w.writerow(["empirical_5.2", fam, r["subset_id"], r["task_id"], int(r["task_id"] not in common), bv[r["task_id"]], r["ablated_tokens"]])
print("done")
