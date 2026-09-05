#!/usr/bin/env python3
"""
STAGE 1 + STAGE 2 -- budget sweep at fixed beta.

Recovers the Qwen inputs from the authoritative machine-readable results on this
filesystem, then runs the validated TMEB Ceiling-Sweep Greedy heuristic for
every (beta, budget) cell with

    beta   in {0.4, 0.6, 0.8}
    budget in {10, 20, 30, 40, 50} per cent

    E_beta(S) = (1-beta)*max_{i in S} e_i + beta*sum_{i in S} e_i
    T_pred(S) = sum_{i in S} t_i

The heuristic is IMPORTED from scripts/reference/run_heuristics.py, byte-identical
to the validated implementation. No MILP. No EMTT. No beta fitting. No model call.
"""
import csv, importlib.util, json, sys
from pathlib import Path

sys.dont_write_bytecode = True
DA  = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
AB  = DA / "ablation_dataset"
NEW = DA / "qwen_tmeb_budgetsweep_empirical"
N_TASKS, EPS = 56, 1e-9
BETAS   = [0.4, 0.6, 0.8]
BUDGETS = [10.0, 20.0, 30.0, 40.0, 50.0]

ACC_SRC  = AB / "rq1_final56_ablation_execution_v1/results/category_accuracy_summary.csv"
TOK_SRC  = AB / "token_counts_v1/results/category_token_summary.csv"
BASE_SRC = AB / "token_counts_v1/results/baseline_validation.csv"

# ---------------------------------------------------------------- STAGE 1
bv = list(csv.DictReader(BASE_SRC.open())); assert len(bv) == N_TASKS
B = sum(int(r["qwen_tokens"]) for r in bv)

acc = {}
for r in csv.DictReader(ACC_SRC.open()):
    if r["model_family"] != "qwen": continue
    assert int(r["total"]) == N_TASKS and float(r["baseline_accuracy_percent"]) == 100.0
    acc[int(r["category_number"])] = dict(variant=r["ablation_variant"], correct=int(r["correct"]),
                                          e=100.0 * (1.0 - int(r["correct"]) / N_TASKS))
tok = {}
for r in csv.DictReader(TOK_SRC.open()):
    if r["model_family"] != "qwen": continue
    assert int(r["tasks"]) == N_TASKS and int(r["sum_baseline_tokens"]) == B
    tok[int(r["category_number"])] = dict(t=int(r["total_tokens_removed"]),
                                          tpct=100.0 * int(r["total_tokens_removed"]) / B)
assert len(acc) == 11 and len(tok) == 11

NAME = {1:"import_statements",2:"global_declarations",3:"function_class_signatures",
        4:"conditional_headers",5:"loop_headers",6:"io_statements",
        7:"return_control_transfer",8:"assignment_expression_operations",
        9:"comments",10:"blank_lines",11:"whitespace_formatting"}
rows1 = []
for c in range(1, 12):
    assert acc[c]["variant"] == "%02d_no_%s" % (c, NAME[c])
    rows1.append(dict(cid="%02d" % c, name=NAME[c], correct=acc[c]["correct"],
                      e=acc[c]["e"], t=tok[c]["t"], tpct=tok[c]["tpct"]))

ref = {r["Category"]: r for r in csv.DictReader((NEW/"reference/qwen_strategy_inputs_released.csv").open())}
bad = [(r["cid"], k) for r in rows1 for k, ok in (
        ("name", ref[r["cid"]]["Name"] == r["name"]),
        ("e_i",  abs(float(ref[r["cid"]]["Error (e_i) pp"]) - r["e"]) <= 1e-4),
        ("t_i",  int(ref[r["cid"]]["Token reduction (t_i)"]) == r["t"])) if not ok]
if bad: raise SystemExit("recovered inputs disagree with the released table: %s" % bad)

with (NEW/"qwen_strategy_inputs.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Category","Name","Error (e_i)","Token reduction (t_i)","Token reduction %"])
    for r in rows1:
        w.writerow([r["cid"], r["name"], "%.4f" % r["e"], r["t"], "%.4f" % r["tpct"]])
print("STAGE 1  B = %d tokens; 11 categories recovered; cross-check vs released table: PASS" % B)

# ---------------------------------------------------------------- STAGE 2
hpath = NEW / "scripts/reference/run_heuristics.py"
spec = importlib.util.spec_from_file_location("validated_tmeb", hpath)
H = importlib.util.module_from_spec(spec); sys.modules["validated_tmeb"] = H
spec.loader.exec_module(H)
mine = {r["Category"]: r for r in csv.DictReader((NEW/"qwen_strategy_inputs.csv").open())}
for s in H.STRAT:
    q = mine[s["id"]]
    assert q["Name"] == s["name"] and abs(float(q["Error (e_i)"]) - s["e"]) < 1e-4
    assert int(q["Token reduction (t_i)"]) == int(s["t"])
assert H.QWEN_BASELINE_TOKENS == B

cells = []
for beta in BETAS:
    for E in BUDGETS:
        S = H.tmeb(beta, E); err, t = H.E_beta(S, beta), H.T_of(S)
        es = [H.BY_ID[i]["e"] for i in S]
        assert abs(err - ((1-beta)*max(es) + beta*sum(es))) < 1e-9
        assert abs(t - sum(H.BY_ID[i]["t"] for i in S)) < 1e-9
        cells.append(dict(beta=beta, budget=E, ids=S, sel="+".join(S),
                          sub="sub_"+"_".join(S),
                          names="+".join(H.BY_ID[i]["name"] for i in S),
                          n=len(S), err=err, tok=int(t), tokpct=100.0*t/B,
                          ok="yes" if err <= E + EPS else "NO"))
assert len(cells) == 15

# cross-check every cell that also appears in the released 5x5 table
rel = list(csv.DictReader((NEW/"reference/qwen_tmeb_heuristic_results_released.csv").open()))
checked = 0
for c in cells:
    m = [x for x in rel if abs(float(x["beta"]) - c["beta"]) < 1e-12
         and abs(float(x["Error budget (pp)"]) - c["budget"]) < 1e-12]
    if not m: continue
    m = m[0]; checked += 1
    assert m["Selected categories"] == c["sel"], (c["beta"], c["budget"])
    assert abs(float(m["Predicted combined error (pp)"]) - c["err"]) < 1e-3
    assert int(m["Total token reduction"]) == c["tok"]
print("STAGE 2  cross-check vs released table: PASS (%d of 15 cells present there)" % checked)

with (NEW/"qwen_tmeb_budgetsweep_predictions.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["beta","Error budget (pp)","Selected category IDs","Selected category names",
                "|S|","Formula error (pp)","Calculated tokens reduced",
                "Calculated token reduction %","Modeled budget satisfied","Subset ID"])
    for c in cells:
        w.writerow(["%g"%c["beta"], "%g"%c["budget"], c["sel"], c["names"], c["n"],
                    "%.4f"%c["err"], c["tok"], "%.4f"%c["tokpct"], c["ok"], c["sub"]])

uniq = {}
for c in cells:
    uniq.setdefault(c["sub"], []).append(c)
subs = sorted(({"subset_id": k,
                "categories": v[0]["sel"],
                "category_names": v[0]["names"],
                "size": v[0]["n"],
                "betas": ";".join("b%g@E%g" % (x["beta"], x["budget"]) for x in v),
                "cells": len(v)} for k, v in uniq.items()), key=lambda s: s["subset_id"])
for p, cols in ((NEW/"selection/physical_subsets.csv", ["subset_id","categories","category_names","size","betas"]),
                (NEW/"selection/unique_combinations.csv", ["subset_id","categories","category_names","size","betas","cells"])):
    with p.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(subs)

(NEW/"audits/stage2_tmeb.json").write_text(json.dumps(dict(
    stage="STAGE 2 -- TMEB budget sweep at fixed beta", executed_on="oneai.ourcloud.ou.edu",
    algorithm="TMEB Ceiling-Sweep Greedy (Algorithm 1)", implementation=str(hpath),
    reimplemented=False, milp_run=False, emtt_run=False, beta_fitted=False,
    betas=["%g"%b for b in BETAS], budgets=["%g"%e for e in BUDGETS],
    cells=15, unique_combinations=len(subs), variants=len(subs)*N_TASKS,
    baseline_tokens=B, cross_check_released_table="PASS (%d cells)" % checked,
    budget_satisfied_all=all(c["ok"] == "yes" for c in cells)), indent=2) + "\n")

for beta in BETAS:
    print("\n=== beta = %g ===" % beta)
    print("%-8s %-32s %-4s %12s %10s %9s %s" % ("budget","selected","|S|","formulaErr","tokens","tok%","ok"))
    for c in [x for x in cells if x["beta"] == beta]:
        print("%-8g %-32s %-4d %11.4f%% %10d %8.2f%% %s" % (
            c["budget"], c["sel"], c["n"], c["err"], c["tok"], c["tokpct"], c["ok"]))
print("\ncells=15  distinct combinations=%d  variants=%d" % (len(subs), len(subs)*N_TASKS))
