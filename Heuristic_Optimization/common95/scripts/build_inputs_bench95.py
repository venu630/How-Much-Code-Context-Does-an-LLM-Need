#!/usr/bin/env python3
"""Stage 1: instance data for strategy selection on the common-95 ablation (Table 10 basis).
e_i = 100*(1 - correct/95) with correct = run 1 (qwen), run 2 (glm, = runs 2-5),
mean over runs 1-10 (claude, gpt); t_i = aggregate tokens removed over the 95 programs
(token_counts_v1, each model's own tokenizer). Read-only on the experiment roots."""
import csv, json, os, statistics as st, sys
C = "<SERVER_ROOT>"
B = C + "/ablation_dataset_bench95"
R = B + "/rq1_bench95_ablation_execution_"
TOK = B + "/token_counts_v1/results/category_token_summary.csv"
OUT = C + "/heuristics_bench95_v1/inputs"
os.makedirs(OUT, exist_ok=True)
API = [R + "v1"] + [R + f"rep{i:02d}" for i in range(2, 11)]
SRC = {"qwen": [R + "v1"], "claude": API, "gpt": API, "glm": [R + "local_rep02"]}
LABEL = {"qwen": "Qwen3-Coder-Next Q8_0", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini", "glm": "GLM-4.5-Air Q5_K_M"}
N = 95
def counts(root, fam):
    d = {}
    for r in csv.DictReader(open(root + "/results/category_error_summary.csv")):
        d[int(r["category_number"])] = int(r[f"{fam}_correct_of_56"])
    assert len(d) == 11, root
    return d
tok = {}
for r in csv.DictReader(open(TOK)):
    tok[(r["model_family"], int(r["category_number"]))] = r
inst = {}
for fam, roots in SRC.items():
    runs = [counts(r, fam) for r in roots]
    bases = {int(tok[(fam, c)]["sum_baseline_tokens"]) for c in range(1, 12)}
    assert len(bases) == 1 and all(int(tok[(fam, c)]["tasks"]) == N for c in range(1, 12))
    base = bases.pop()
    cats = []
    for c in range(1, 12):
        vals = [x[c] for x in runs]
        mean = st.mean(vals)
        t = int(tok[(fam, c)]["total_tokens_removed"])
        cats.append({"id": f"{c:02d}", "name": tok[(fam, c)]["category_name"],
                     "correct_mean": mean, "correct_runs": vals,
                     "e": 100.0 * (1.0 - mean / N), "t": t, "tpct": 100.0 * t / base})
    inst[fam] = {"label": LABEL[fam], "n_tasks": N, "baseline_tokens": base,
                 "runs": [os.path.basename(r) for r in roots], "basis":
                 {"qwen": "run 1 (deterministic; runs 2-5 byte-identical)", "glm": "run 2 (runs 2-5 byte-identical)",
                  "claude": "mean over runs 1-10", "gpt": "mean over runs 1-10"}[fam], "categories": cats}
    with open(f"{OUT}/{fam}_strategy_inputs.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Category", "Name", "Correct of 95 (basis)", "Error (e_i) pp", "Token reduction (t_i)", "Token reduction %", "runs"])
        for s in cats:
            w.writerow([s["id"], s["name"], f"{s['correct_mean']:.4f}", f"{s['e']:.4f}", s["t"], f"{s['tpct']:.4f}", len(s["correct_runs"])])
    print(f"[inputs] {fam}: basis={inst[fam]['basis']}; baseline={base}; sum t_i={sum(s['t'] for s in cats)} ({100*sum(s['t'] for s in cats)/base:.2f}%); e_i=" + " ".join(f"{s['e']:.2f}" for s in cats))
json.dump(inst, open(f"{OUT}/instance_data.json", "w"), indent=1)
print("[inputs] written", OUT)
