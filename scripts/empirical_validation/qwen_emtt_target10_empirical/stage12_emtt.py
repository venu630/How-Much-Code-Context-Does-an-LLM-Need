#!/usr/bin/env python3
"""
STAGE 1 + STAGE 2 -- EMTT (Algorithm 2, Marginal-Cost Greedy Covering).

Recovers the Qwen inputs from the authoritative machine-readable results, then
runs EMTT for beta in {0.4, 0.6, 0.7, 0.8, 1} at one token target.

    minimise  E_beta(S) = (1-beta)*max_{i in S} e_i + beta*sum_{i in S} e_i
    subject to  T(S) = sum_{i in S} t_i  >=  target

The heuristic is IMPORTED from scripts/reference/run_heuristics.py, byte-identical
to the validated implementation. No TMEB, no MILP, no beta fitting, no model call.
"""
import csv, importlib.util, json, sys
from pathlib import Path

sys.dont_write_bytecode = True
TARGET_PCT = 10.0                      # <<< the only per-experiment constant
DA  = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
AB  = DA / "ablation_dataset"
NEW = DA / ("qwen_emtt_target%g_empirical" % TARGET_PCT)
N_TASKS, EPS = 56, 1e-9
BETAS = [0.4, 0.6, 0.7, 0.8, 1.0]

ACC_SRC  = AB / "rq1_final56_ablation_execution_v1/results/category_accuracy_summary.csv"
TOK_SRC  = AB / "token_counts_v1/results/category_token_summary.csv"
BASE_SRC = AB / "token_counts_v1/results/baseline_validation.csv"

# ------------------------------------------------------------------ STAGE 1
bv = list(csv.DictReader(BASE_SRC.open())); assert len(bv) == N_TASKS
B = sum(int(r["qwen_tokens"]) for r in bv)
acc, tok = {}, {}
for r in csv.DictReader(ACC_SRC.open()):
    if r["model_family"] == "qwen":
        assert int(r["total"]) == N_TASKS and float(r["baseline_accuracy_percent"]) == 100.0
        acc[int(r["category_number"])] = dict(variant=r["ablation_variant"], correct=int(r["correct"]),
                                              e=100.0*(1.0-int(r["correct"])/N_TASKS))
for r in csv.DictReader(TOK_SRC.open()):
    if r["model_family"] == "qwen":
        assert int(r["tasks"]) == N_TASKS and int(r["sum_baseline_tokens"]) == B
        tok[int(r["category_number"])] = dict(t=int(r["total_tokens_removed"]),
                                              tpct=100.0*int(r["total_tokens_removed"])/B)
assert len(acc) == 11 and len(tok) == 11
NAME = {1:"import_statements",2:"global_declarations",3:"function_class_signatures",
        4:"conditional_headers",5:"loop_headers",6:"io_statements",
        7:"return_control_transfer",8:"assignment_expression_operations",
        9:"comments",10:"blank_lines",11:"whitespace_formatting"}
rows1 = []
for c in range(1, 12):
    assert acc[c]["variant"] == "%02d_no_%s" % (c, NAME[c])
    rows1.append(dict(cid="%02d"%c, name=NAME[c], correct=acc[c]["correct"],
                      e=acc[c]["e"], t=tok[c]["t"], tpct=tok[c]["tpct"]))
ref = {r["Category"]: r for r in csv.DictReader((NEW/"reference/qwen_strategy_inputs_released.csv").open())}
bad = [(r["cid"],k) for r in rows1 for k,ok in (
        ("name", ref[r["cid"]]["Name"] == r["name"]),
        ("e_i",  abs(float(ref[r["cid"]]["Error (e_i) pp"]) - r["e"]) <= 1e-4),
        ("t_i",  int(ref[r["cid"]]["Token reduction (t_i)"]) == r["t"])) if not ok]
if bad: raise SystemExit("recovered inputs disagree with the released table: %s" % bad)
with (NEW/"qwen_strategy_inputs.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Category","Name","Error (e_i)","Token reduction (t_i)","Token reduction %"])
    for r in rows1: w.writerow([r["cid"], r["name"], "%.4f"%r["e"], r["t"], "%.4f"%r["tpct"]])
print("STAGE 1  B = %d tokens; 11 categories recovered; cross-check vs released table: PASS" % B)

# ------------------------------------------------------------------ STAGE 2
hpath = NEW / "scripts/reference/run_heuristics.py"
spec = importlib.util.spec_from_file_location("validated", hpath)
H = importlib.util.module_from_spec(spec); sys.modules["validated"] = H; spec.loader.exec_module(H)
mine = {r["Category"]: r for r in csv.DictReader((NEW/"qwen_strategy_inputs.csv").open())}
for s in H.STRAT:
    q = mine[s["id"]]
    assert q["Name"] == s["name"] and abs(float(q["Error (e_i)"]) - s["e"]) < 1e-4
    assert int(q["Token reduction (t_i)"]) == int(s["t"])
assert H.QWEN_BASELINE_TOKENS == B

TARGET_TOKENS = B * TARGET_PCT / 100.0
cells = []
for beta in BETAS:
    S = H.emtt(beta, TARGET_TOKENS)
    if S is None: raise SystemExit("EMTT infeasible at beta=%g target=%g%%" % (beta, TARGET_PCT))
    err, t = H.E_beta(S, beta), H.T_of(S)
    es = [H.BY_ID[i]["e"] for i in S]
    assert abs(err - ((1-beta)*max(es) + beta*sum(es))) < 1e-9
    assert abs(t - sum(H.BY_ID[i]["t"] for i in S)) < 1e-9
    cells.append(dict(beta=beta, sel="+".join(S), sub="sub_"+"_".join(S),
                      names="+".join(H.BY_ID[i]["name"] for i in S), n=len(S),
                      err=err, tok=int(t), tokpct=100.0*t/B,
                      ok="yes" if t >= TARGET_TOKENS - EPS else "NO"))
assert len(cells) == 5

rel = [r for r in csv.DictReader((NEW/"reference/qwen_emtt_heuristic_results_released.csv").open())
       if abs(float(r["Token target %"]) - TARGET_PCT) < 1e-12]
checked = 0
for c in cells:
    m = [x for x in rel if abs(float(x["beta"]) - c["beta"]) < 1e-12]
    if not m: continue
    m = m[0]; checked += 1
    assert m["Selected categories"] == c["sel"], (c["beta"], m["Selected categories"], c["sel"])
    assert abs(float(m["Predicted combined error (pp)"]) - c["err"]) < 1e-3
    assert int(m["Actual modeled token reduction"]) == c["tok"]
print("STAGE 2  cross-check vs released EMTT table: PASS (%d of 5 betas present there)" % checked)

with (NEW/("qwen_emtt_target%g_predictions.csv" % TARGET_PCT)).open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["beta","Token target %","Token target (tokens)","Selected category IDs",
                "Selected category names","|S|","Formula error (pp)","Calculated tokens reduced",
                "Calculated token reduction %","Token target satisfied","Subset ID"])
    for c in cells:
        w.writerow(["%g"%c["beta"], "%g"%TARGET_PCT, "%.2f"%TARGET_TOKENS, c["sel"], c["names"],
                    c["n"], "%.4f"%c["err"], c["tok"], "%.4f"%c["tokpct"], c["ok"], c["sub"]])

uniq = {}
for c in cells: uniq.setdefault(c["sub"], []).append(c)
subs = sorted(({"subset_id":k, "categories":v[0]["sel"], "category_names":v[0]["names"],
                "size":v[0]["n"], "betas":"+".join("%g"%x["beta"] for x in v)}
               for k,v in uniq.items()), key=lambda s: s["subset_id"])
for p, cols in ((NEW/"selection/physical_subsets.csv", ["subset_id","categories","category_names","size","betas"]),
                (NEW/"selection/unique_combinations.csv", ["subset_id","categories","category_names","size","betas"])):
    with p.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(subs)

(NEW/"audits/stage2_emtt.json").write_text(json.dumps(dict(
    stage="STAGE 2 -- EMTT heuristic", executed_on="oneai.ourcloud.ou.edu",
    algorithm="EMTT Marginal-Cost Greedy Covering (Algorithm 2)",
    implementation=str(hpath), reimplemented=False, tmeb_run=False, milp_run=False,
    beta_fitted=False, betas=["%g"%b for b in BETAS],
    token_target_percent=TARGET_PCT, token_target_tokens=TARGET_TOKENS,
    baseline_tokens=B, rows=5, unique_combinations=len(subs),
    cross_check_released_table="PASS (%d betas)" % checked,
    target_satisfied_all=all(c["ok"]=="yes" for c in cells)), indent=2) + "\n")

print("\n%-6s %-10s %-24s %-4s %12s %10s %9s %s" % (
    "beta","target","selected","|S|","formulaErr","tokens","tok%","met?"))
for c in cells:
    print("%-6g %-10s %-24s %-4d %11.4f%% %10d %8.2f%% %s" % (
        c["beta"], "%g%%"%TARGET_PCT, c["sel"], c["n"], c["err"], c["tok"], c["tokpct"], c["ok"]))
print("\nunique combinations: %d" % len(subs))
for s in subs: print("  %-20s %-16s |S|=%d  beta = %s" % (
    s["subset_id"], s["categories"], s["size"], s["betas"].replace("+",", ")))
