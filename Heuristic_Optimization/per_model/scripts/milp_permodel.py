#!/usr/bin/env python3
# PORTED 2026-11-21 from heuristics_bench95_v1/scripts/milp_bench95.py onto the per-model solved sets (N per model); changes: ROOT and the N in e_i.
"""Stage 3: exact MILP (HiGHS) for the same 200 configurations, certified by exhaustive enumeration
of all 2^11 subsets in exact rational arithmetic; agreement with the heuristic selections.
MILP: binary x_i, continuous m >= e_i x_i; E_beta = (1-beta) m + beta sum e_i x_i.
TMEB: max sum t_i x_i s.t. E_beta <= E.   EMTT: min E_beta s.t. sum t_i x_i >= tau."""
import csv, json, os, sys
from fractions import Fraction as F
from itertools import combinations
import highspy
C = "<SERVER_ROOT>"
ROOT = C + "/heuristics_permodel_bench_v1"
INST = json.load(open(ROOT + "/inputs/instance_data.json"))
OUT = ROOT + "/milp"; os.makedirs(OUT, exist_ok=True)
BETAS = ["0", "0.4", "0.6", "0.8", "1"]
BUDGETS = ["5", "7", "16", "48", "80"]
TARGETS = ["5", "7", "13", "27", "42"]
LABEL = {f: INST[f]["label"] for f in INST}
TOL = 1e-6

def exact_inst(fam):
    cats = INST[fam]["categories"]
    ids = [s["id"] for s in cats]
    e = {s["id"]: F(s["correct_mean"]).limit_denominator(10**6) for s in cats}   # e_i = 100(1-c/95) exactly
    e = {i: 100 * (1 - e[i] / INST[fam]["n_tasks"]) for i in ids}
    t = {s["id"]: F(int(s["t"])) for s in cats}
    return ids, e, t, F(INST[fam]["baseline_tokens"])

def E_exact(S, e, beta):
    if not S: return F(0)
    es = [e[i] for i in S]; return (1 - beta) * max(es) + beta * sum(es)

def enumerate_opt(ids, e, t, beta, kind, bound):
    """All subsets; returns (opt objective, list of optimal subsets) exactly."""
    best, sets = None, []
    n = len(ids)
    for mask in range(1 << n):
        S = tuple(ids[k] for k in range(n) if mask >> k & 1)
        T = sum(t[i] for i in S); E = E_exact(S, e, beta)
        if kind == "tmeb":
            if E > bound: continue
            obj = T; better = best is None or obj > best
        else:
            if T < bound: continue
            obj = E; better = best is None or obj < best
        if better: best, sets = obj, [S]
        elif obj == best: sets.append(S)
    return best, sets

def solve_highs(ids, e, t, beta, kind, bound):
    h = highspy.Highs(); h.setOptionValue("output_flag", False); h.setOptionValue("mip_rel_gap", 0.0); h.setOptionValue("mip_abs_gap", 0.0)
    n = len(ids); inf = highspy.kHighsInf
    # variables: x_0..x_{n-1} binary, m continuous >= 0
    x = [h.addVariable(lb=0, ub=1) for _ in range(n)]
    m = h.addVariable(lb=0, ub=inf)
    for k in range(n): h.changeColIntegrality(k, highspy.HighsVarType.kInteger)
    ef = [float(e[i]) for i in ids]; tf = [float(t[i]) for i in ids]; b = float(beta)
    for k in range(n): h.addConstr(m - ef[k] * x[k] >= 0)
    Ebeta = (1 - b) * m + sum(ef[k] * x[k] for k in range(n))*b
    if kind == "tmeb":
        h.addConstr(Ebeta <= float(bound))
        h.maximize(sum(tf[k] * x[k] for k in range(n)))
    else:
        h.addConstr(sum(tf[k] * x[k] for k in range(n)) >= float(bound))
        h.minimize(Ebeta)
    st = h.getModelStatus(); assert st == highspy.HighsModelStatus.kOptimal, st
    sol = h.getSolution().col_value
    S = tuple(ids[k] for k in range(n) if sol[k] > 0.5)
    return S, h.getInfo().objective_function_value

def read_heur(fam, kind):
    d = {}
    for r in csv.DictReader(open(f"{ROOT}/results/{fam}_{kind}_heuristic_results.csv")):
        key = (r["beta"], r["Error budget (pp)"] if kind == "tmeb" else r["Token target %"])
        sel = r["Selected categories"]; d[key] = tuple() if sel == "(empty)" else tuple(sel.split("+"))
        if kind == "emtt":
            s0 = r["Delete-only selection"]; d[key + ("d",)] = tuple() if s0 == "(empty)" else tuple(s0.split("+"))
    return d

rows = []; summary = {}
for fam in ["qwen", "claude", "gpt", "glm"]:
    ids, e, t, base = exact_inst(fam)
    summary[fam] = {}
    for kind, levels in (("tmeb", BUDGETS), ("emtt", TARGETS)):
        heur = read_heur(fam, kind)
        strict = tie = beaten = feas = 0; strict_d = tie_d = beaten_d = 0; multi = 0
        for bs in BETAS:
            beta = F(bs)
            for lv in levels:
                bound = F(lv) if kind == "tmeb" else base * F(lv) / 100
                opt, sets = enumerate_opt(ids, e, t, beta, kind, bound)
                S_m, obj_m = solve_highs(ids, e, t, beta, kind, bound)
                # certify HiGHS: feasible and attains the enumerated optimum
                T_m = sum(t[i] for i in S_m); E_m = E_exact(S_m, e, beta)
                if kind == "tmeb": ok_m = E_m <= bound and T_m == opt
                else: ok_m = T_m >= bound and E_m == opt
                assert ok_m, (fam, kind, bs, lv, S_m, opt, sets)
                if len(sets) > 1: multi += 1
                H = heur[(bs, lv)]; T_h = sum(t[i] for i in H); E_h = E_exact(H, e, beta)
                h_feas = (E_h <= bound) if kind == "tmeb" else (T_h >= bound)
                h_obj = T_h if kind == "tmeb" else E_h
                h_strict = (tuple(sorted(H)) == tuple(sorted(S_m)))
                h_tie = h_feas and h_obj == opt
                h_beaten = (not h_feas) or (opt > h_obj if kind == "tmeb" else opt < h_obj)
                strict += h_strict; tie += h_tie; beaten += h_beaten; feas += h_feas
                rec = {"model_family": fam, "problem": kind.upper() if kind == "tmeb" else "EMTT_2", "beta": bs, "level": lv,
                       "heuristic_set": "+".join(H) or "(empty)", "milp_set": "+".join(S_m) or "(empty)",
                       "n_optimal_sets": len(sets), "optimal_sets": " | ".join("+".join(s) or "(empty)" for s in sets),
                       "heuristic_objective": f"{float(h_obj):.4f}", "milp_objective": f"{float(opt):.4f}",
                       "heuristic_feasible": h_feas, "strict_agree": h_strict, "tie_adjusted_agree": h_tie, "beaten": h_beaten}
                if kind == "emtt":
                    D = heur[(bs, lv, "d")]; T_d = sum(t[i] for i in D); E_d = E_exact(D, e, beta)
                    d_feas = T_d >= bound; d_strict = tuple(sorted(D)) == tuple(sorted(S_m)); d_tie = d_feas and E_d == opt; d_beaten = (not d_feas) or opt < E_d
                    strict_d += d_strict; tie_d += d_tie; beaten_d += d_beaten
                    rec.update({"delete_only_set": "+".join(D) or "(empty)", "delete_only_objective": f"{float(E_d):.4f}", "delete_only_strict": d_strict, "delete_only_tie_adjusted": d_tie, "delete_only_beaten": d_beaten})
                rows.append(rec)
        summary[fam][kind] = {"strict": strict, "tie": tie, "beaten": beaten, "feasible": feas, "multi_optima": multi, "n": len(levels)*len(BETAS)}
        if kind == "emtt": summary[fam][kind].update({"delete_only_strict": strict_d, "delete_only_tie": tie_d, "delete_only_beaten": beaten_d})
        N=len(levels)*len(BETAS); print(f"[milp] {fam} {kind}: strict {strict}/{N} tie-adj {tie}/{N} beaten {beaten}/{N} feasible {feas}/{N} multi-optima {multi}" + (f" | delete-only strict {strict_d} tie {tie_d} beaten {beaten_d}" if kind == "emtt" else ""))
keys = ["model_family", "problem", "beta", "level", "heuristic_set", "milp_set", "n_optimal_sets", "optimal_sets", "heuristic_objective", "milp_objective", "heuristic_feasible", "strict_agree", "tie_adjusted_agree", "beaten", "delete_only_set", "delete_only_objective", "delete_only_strict", "delete_only_tie_adjusted", "delete_only_beaten"]
with open(f"{OUT}/milp_vs_heuristic_all.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=keys); w.writeheader()
    for r in rows: w.writerow({k: r.get(k, "") for k in keys})
json.dump(summary, open(f"{OUT}/milp_summary.json", "w"), indent=1)
# LaTeX summary table
tot = {k: 0 for k in ["ts", "tt", "es", "et", "b", "f", "ds", "dt", "db"]}
L = []
for fam in ["qwen", "claude", "gpt", "glm"]:
    a, b_ = summary[fam]["tmeb"], summary[fam]["emtt"]
    os_, ot = a["strict"] + b_["strict"], a["tie"] + b_["tie"]; bt = a["beaten"] + b_["beaten"]; fe = a["feasible"] + b_["feasible"]
    for k, v in zip(["ts", "tt", "es", "et", "b", "f", "ds", "dt", "db"], [a["strict"], a["tie"], b_["strict"], b_["tie"], bt, fe, b_["delete_only_strict"], b_["delete_only_tie"], b_["delete_only_beaten"]]): tot[k] += v
    lab = LABEL[fam].replace("_", "\\_")
    n=a['n']; L.append(f"{lab} & {a['strict']}/{n} & {a['tie']}/{n} & {b_['strict']}/{n} & {b_['tie']}/{n} & {os_}/{2*n} ({100*os_/(2*n):.1f}\\%) & {ot}/{2*n} ({100*ot/(2*n):.1f}\\%) & {bt}/{2*n} & {fe}/{2*n} \\\\")
L.append("\\midrule")
n4=4*summary['qwen']['tmeb']['n']; L.append(f"All models & {tot['ts']}/{n4} & {tot['tt']}/{n4} & {tot['es']}/{n4} & {tot['et']}/{n4} & {tot['ts']+tot['es']}/{2*n4} ({100*(tot['ts']+tot['es'])/(2*n4):.1f}\\%) & {tot['tt']+tot['et']}/{2*n4} ({100*(tot['tt']+tot['et'])/(2*n4):.1f}\\%) & {tot['b']}/{2*n4} & {tot['f']}/{2*n4} \\\\")
open(f"{OUT}/milp_summary_rows.tex", "w").write("\n".join(L) + "\n")
print("[milp] delete-only totals: strict", tot["ds"], "tie", tot["dt"], "beaten", tot["db"], "| multi-optima configs:", sum(summary[f][k]["multi_optima"] for f in summary for k in summary[f]))
print("[milp] all HiGHS solutions certified against exhaustive enumeration; model calls: 0")
