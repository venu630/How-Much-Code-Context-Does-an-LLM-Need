#!/usr/bin/env python3
"""
STAGE 1 + STAGE 2 (remote) -- recover the Qwen inputs and run TMEB at E = 10 pp
for beta in {0.4, 0.6, 0.7, 0.8, 1}.

STAGE 1. e_i and t_i are READ from the authoritative machine-readable Qwen
results on this filesystem; nothing is invented or edited.
  e_i : ablation_dataset/rq1_final56_ablation_execution_v1/results/
        category_accuracy_summary.csv      e_i = 100*(1 - correct/56)
  t_i : ablation_dataset/token_counts_v1/results/category_token_summary.csv
        t_i = sum_baseline_tokens - sum_ablated_tokens (Qwen native tokenizer)
  B   : ablation_dataset/token_counts_v1/results/baseline_validation.csv = 54976
The derived table is cross-checked against the released strategy-input table.

STAGE 2. The TMEB Ceiling-Sweep Greedy heuristic is IMPORTED verbatim from the
validated implementation (scripts/reference/run_heuristics.py, byte-identical to
heuristic_optimization/run_heuristics.py) and is not reimplemented.
  E_beta(S) = (1-beta)*max_{i in S} e_i + beta*sum_{i in S} e_i
  T_pred(S) = sum_{i in S} t_i
No MILP. No EMTT. No other budget. No beta fitting. No model is called.
"""
import csv, importlib.util, json, sys
from pathlib import Path

sys.dont_write_bytecode = True

DA   = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
AB   = DA / "ablation_dataset"
NEW  = DA / "qwen_tmeb_budget20_empirical"
N_TASKS = 56
BUDGET  = 20.0
BETAS   = [0.4, 0.6, 0.7, 0.8, 1.0]
EPS     = 1e-9

ACC_SRC  = AB / "rq1_final56_ablation_execution_v1/results/category_accuracy_summary.csv"
TOK_SRC  = AB / "token_counts_v1/results/category_token_summary.csv"
BASE_SRC = AB / "token_counts_v1/results/baseline_validation.csv"

# ------------------------------------------------------------------ STAGE 1
bv = list(csv.DictReader(BASE_SRC.open()))
assert len(bv) == N_TASKS, len(bv)
B = sum(int(r["qwen_tokens"]) for r in bv)

acc = {}
for r in csv.DictReader(ACC_SRC.open()):
    if r["model_family"] != "qwen":
        continue
    assert int(r["total"]) == N_TASKS and float(r["baseline_accuracy_percent"]) == 100.0
    acc[int(r["category_number"])] = dict(variant=r["ablation_variant"],
                                          correct=int(r["correct"]),
                                          e=100.0 * (1.0 - int(r["correct"]) / N_TASKS))
assert len(acc) == 11, sorted(acc)

tok = {}
for r in csv.DictReader(TOK_SRC.open()):
    if r["model_family"] != "qwen":
        continue
    assert int(r["tasks"]) == N_TASKS and int(r["sum_baseline_tokens"]) == B
    tok[int(r["category_number"])] = dict(t=int(r["total_tokens_removed"]),
                                          tpct=100.0 * int(r["total_tokens_removed"]) / B)
assert len(tok) == 11, sorted(tok)

NAME = {1:"import_statements", 2:"global_declarations", 3:"function_class_signatures",
        4:"conditional_headers", 5:"loop_headers", 6:"io_statements",
        7:"return_control_transfer", 8:"assignment_expression_operations",
        9:"comments", 10:"blank_lines", 11:"whitespace_formatting"}

rows1 = []
for c in range(1, 12):
    assert acc[c]["variant"] == "%02d_no_%s" % (c, NAME[c]), acc[c]["variant"]
    rows1.append(dict(cid="%02d" % c, name=NAME[c], correct=acc[c]["correct"],
                      e=acc[c]["e"], t=tok[c]["t"], tpct=tok[c]["tpct"]))

ref = {r["Category"]: r for r in csv.DictReader((NEW/"reference/qwen_strategy_inputs_released.csv").open())}
bad = []
for r in rows1:
    q = ref[r["cid"]]
    if q["Name"] != r["name"]:                                bad.append((r["cid"], "name"))
    if abs(float(q["Error (e_i) pp"]) - r["e"]) > 1e-4:        bad.append((r["cid"], "e_i"))
    if int(q["Token reduction (t_i)"]) != r["t"]:              bad.append((r["cid"], "t_i"))
    if abs(float(q["Token reduction %"]) - r["tpct"]) > 1e-4:  bad.append((r["cid"], "t_pct"))
if bad:
    raise SystemExit("recovered inputs disagree with the released table: %s" % bad)

with (NEW/"qwen_strategy_inputs.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Category", "Name", "Error (e_i)", "Token reduction (t_i)", "Token reduction %"])
    for r in rows1:
        w.writerow([r["cid"], r["name"], "%.4f" % r["e"], r["t"], "%.4f" % r["tpct"]])

(NEW/"audits/stage1_recovery.json").write_text(json.dumps(dict(
    stage="STAGE 1 -- recover Qwen inputs", executed_on="oneai.ourcloud.ou.edu",
    model="Qwen3-Coder-Next Q8_0 (qwen3-coder-next:q8_0)",
    tasks=N_TASKS, categories=11, baseline_tokens=B,
    e_source=str(ACC_SRC), t_source=str(TOK_SRC), baseline_source=str(BASE_SRC),
    cross_check_reference=str(NEW/"reference/qwen_strategy_inputs_released.csv"),
    cross_check="PASS", values_invented_or_edited=False), indent=2) + "\n")

print("STAGE 1  baseline tokens B = %d" % B)
print("%-4s %-34s %8s %11s %12s %11s" % ("Cat", "Name", "corr/56", "e_i (pp)", "t_i (tok)", "t_i (%)"))
for r in rows1:
    print("%-4s %-34s %5d/56 %11.4f %12d %10.4f%%" % (
        r["cid"], r["name"], r["correct"], r["e"], r["t"], r["tpct"]))
print("sum t_i = %d (%.4f%%)  |  cross-check vs released table: PASS" % (
    sum(r["t"] for r in rows1), 100.0*sum(r["t"] for r in rows1)/B))

# ------------------------------------------------------------------ STAGE 2
hpath = NEW / "scripts/reference/run_heuristics.py"
spec = importlib.util.spec_from_file_location("validated_tmeb", hpath)
H = importlib.util.module_from_spec(spec); sys.modules["validated_tmeb"] = H
spec.loader.exec_module(H)

mine = {r["Category"]: r for r in csv.DictReader((NEW/"qwen_strategy_inputs.csv").open())}
assert len(H.STRAT) == 11
for s in H.STRAT:
    q = mine[s["id"]]
    assert q["Name"] == s["name"] and abs(float(q["Error (e_i)"]) - s["e"]) < 1e-4
    assert int(q["Token reduction (t_i)"]) == int(s["t"])
assert H.QWEN_BASELINE_TOKENS == B

rows2 = []
for beta in BETAS:
    S = H.tmeb(beta, BUDGET)
    err, t = H.E_beta(S, beta), H.T_of(S)
    es = [H.BY_ID[i]["e"] for i in S]
    assert abs(err - ((1-beta)*max(es) + beta*sum(es))) < 1e-9
    assert abs(t - sum(H.BY_ID[i]["t"] for i in S)) < 1e-9
    rows2.append(dict(beta=beta, sel="+".join(S),
                      names="+".join(H.BY_ID[i]["name"] for i in S),
                      n=len(S), err=err, tok=int(t), tokpct=100.0*t/B,
                      ok="yes" if err <= BUDGET + EPS else "NO"))
assert len(rows2) == 5

# cross-check any beta that also appears in the released 5x5 table
relrows = [r for r in csv.DictReader((NEW/"reference/qwen_tmeb_heuristic_results_released.csv").open())
           if float(r["Error budget (pp)"]) == BUDGET]
checked = 0
for r in rows2:
    m = [x for x in relrows if abs(float(x["beta"]) - r["beta"]) < 1e-12]
    if not m: continue
    m = m[0]; checked += 1
    assert m["Selected categories"] == r["sel"], (r["beta"], m["Selected categories"], r["sel"])
    assert abs(float(m["Predicted combined error (pp)"]) - r["err"]) < 1e-3
    assert int(m["Total token reduction"]) == r["tok"]
print("\nSTAGE 2  cross-check vs released budget-10 table: PASS (%d of 5 betas present there)" % checked)

with (NEW/"qwen_tmeb_budget20_predictions.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["beta", "Error budget (pp)", "Selected category IDs", "Selected category names",
                "|S|", "Formula error (pp)", "Calculated tokens reduced",
                "Calculated token reduction %", "Modeled budget satisfied"])
    for r in rows2:
        w.writerow(["%g" % r["beta"], "%g" % BUDGET, r["sel"], r["names"], r["n"],
                    "%.4f" % r["err"], r["tok"], "%.4f" % r["tokpct"], r["ok"]])

uniq = {}
for r in rows2:
    uniq.setdefault(r["sel"], []).append(r["beta"])
subs = sorted(({"subset_id": "sub_" + sel.replace("+", "_"), "categories": sel,
                "category_names": next(r["names"] for r in rows2 if r["sel"] == sel),
                "size": len(sel.split("+")),
                "betas": "+".join("%g" % b for b in bs),
                "generations_required": 56} for sel, bs in uniq.items()),
               key=lambda s: s["subset_id"])
for p, cols in ((NEW/"selection/unique_combinations.csv",
                 ["subset_id","categories","category_names","size","betas","generations_required"]),
                (NEW/"selection/physical_subsets.csv",
                 ["subset_id","categories","category_names","size","betas"])):
    with p.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader(); w.writerows(subs)

(NEW/"audits/stage2_tmeb.json").write_text(json.dumps(dict(
    stage="STAGE 2 -- TMEB heuristic", executed_on="oneai.ourcloud.ou.edu",
    algorithm="TMEB Ceiling-Sweep Greedy (Algorithm 1)", implementation=str(hpath),
    implementation_md5="847d7c33e9ea191dbc0e8ba30fe4c45e", reimplemented=False,
    milp_run=False, emtt_run=False, beta_fitted=False,
    error_budget_pp=BUDGET, betas=["%g" % b for b in BETAS],
    error_formula="E_beta(S) = (1-beta)*max_{i in S} e_i + beta*sum_{i in S} e_i",
    token_formula="T_pred(S) = sum_{i in S} t_i",
    baseline_tokens=B, rows=5, unique_combinations=len(subs),
    total_generations_required=56*len(subs),
    cross_check_released_table="PASS (%d betas overlap)" % checked,
    budget_satisfied_all=all(r["ok"] == "yes" for r in rows2)), indent=2) + "\n")

print("\n%-6s %-8s %-14s %-4s %14s %13s %12s %10s" % (
    "beta","budget","Selected","|S|","Formula Error","Calc Tokens","Calc Token%","budget ok"))
for r in rows2:
    print("%-6g %-8g %-14s %-4d %11.4f pp %13d %11.4f%% %10s" % (
        r["beta"], BUDGET, r["sel"], r["n"], r["err"], r["tok"], r["tokpct"], r["ok"]))
print("\nunique category combinations: %d" % len(subs))
for s in subs:
    print("  %-18s %-14s |S|=%d  beta = %s   (56 generations)" % (
        s["subset_id"], s["categories"], s["size"], s["betas"].replace("+", ", ")))
print("total Qwen generations required: 56 x %d = %d" % (len(subs), 56*len(subs)))
