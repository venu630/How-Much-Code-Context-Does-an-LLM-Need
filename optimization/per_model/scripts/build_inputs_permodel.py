#!/usr/bin/env python3
"""Stage 1 (per-model solved sets): instance data for strategy selection on each model's own solved set
(Section 2.2 basis, run 1: Qwen 205, Claude 309, GPT 200, GLM 161 problems).
e_i = 100*(1 - correct/N) from ablation_dataset_per_model_results_bench/per_model_category_summary.csv;
t_i = aggregate tokens removed over the N programs, counted with the model's own tokenizer
(ablation_dataset_bench_<fam><N>/token_counts_v1/results/category_token_summary.csv, own-family rows).
Read-only on the experiment roots. Ported from heuristics_bench95_v1/scripts/build_inputs_bench95.py."""
import csv, json, os
C = "<SERVER_ROOT>"
ACC = C + "/ablation_dataset_per_model_results_bench/per_model_category_summary.csv"
OUT = C + "/heuristics_permodel_bench_v1/inputs"
os.makedirs(OUT, exist_ok=True)
SETS = {"qwen": "qwen205", "claude": "claude309", "gpt": "gpt200", "glm": "glm161"}
LABEL = {"qwen": "Qwen3-Coder-Next Q8_0", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini", "glm": "GLM-4.5-Air Q5_K_M"}
acc = {}
for r in csv.DictReader(open(ACC)):
    acc[(r["model_family"], int(r["category_number"]))] = r
inst = {}
for fam, ds in SETS.items():
    tok = {}
    for r in csv.DictReader(open(f"{C}/ablation_dataset_bench_{ds}/token_counts_v1/results/category_token_summary.csv")):
        if r["model_family"] == fam: tok[int(r["category_number"])] = r
    assert len(tok) == 11, (fam, len(tok))
    N = {int(acc[(fam, c)]["tasks"]) for c in range(1, 12)}; assert len(N) == 1; N = N.pop()
    assert all(int(tok[c]["tasks"]) == N for c in range(1, 12)), fam
    bases = {int(tok[c]["sum_baseline_tokens"]) for c in range(1, 12)}; assert len(bases) == 1; base = bases.pop()
    cats = []
    for c in range(1, 12):
        corr = int(acc[(fam, c)]["correct"]); t = int(tok[c]["total_tokens_removed"])
        cats.append({"id": f"{c:02d}", "name": tok[c]["category_name"], "correct_mean": corr, "correct_runs": [corr],
                     "e": 100.0 * (1.0 - corr / N), "t": t, "tpct": 100.0 * t / base})
        assert abs(cats[-1]["e"] - float(acc[(fam, c)]["ablation_error_percent"])) < 0.01, (fam, c)
    inst[fam] = {"label": LABEL[fam], "n_tasks": N, "dataset": ds, "baseline_tokens": base, "runs": ["run 1"],
                 "basis": "run 1 of the per-model ablation (Section 2.2)", "categories": cats}
    with open(f"{OUT}/{fam}_strategy_inputs.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Category", "Name", f"Correct of N (basis)", "N", "Error (e_i) pp", "Token reduction (t_i)", "Token reduction %", "runs"])
        for s in cats:
            w.writerow([s["id"], s["name"], s["correct_mean"], N, f"{s['e']:.4f}", s["t"], f"{s['tpct']:.4f}", 1])
    print(f"[inputs] {fam}: N={N}; baseline={base}; sum t_i={sum(s['t'] for s in cats)} ({100*sum(s['t'] for s in cats)/base:.2f}%); e_i=" + " ".join(f"{s['e']:.2f}" for s in cats))
json.dump(inst, open(f"{OUT}/instance_data.json", "w"), indent=1)
print("[inputs] written", OUT)
