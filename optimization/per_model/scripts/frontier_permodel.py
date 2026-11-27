#!/usr/bin/env python3
# PORTED 2026-11-21 from heuristics_bench95_v1/scripts/frontier_bench95.py onto the per-model solved sets (N per model); changes: ROOT and the N in e_i.
"""Stage 4: exhaustive enumeration of all 2^11 category subsets per model, predicted (E_beta, T) for every
subset under the beta model of Section 3, Pareto frontiers per (model, beta), knee points, MILP verification
of every frontier point (TMEB at the point's error gives its reduction; EMTT at the point's reduction gives
its error), and the data for budget selection. Exact rational arithmetic; HiGHS for the MILP checks.
Uses only ablation-derived predicted errors (instance_data.json)."""
import csv, json, os, sys
from fractions import Fraction as F
import highspy
C = "<SERVER_ROOT>"
ROOT = C + "/heuristics_permodel_bench_v1"
INST = json.load(open(ROOT + "/inputs/instance_data.json"))
OUT = ROOT + "/frontier"; os.makedirs(OUT, exist_ok=True)
FAMS = ["qwen", "claude", "gpt", "glm"]
BETAS = [F(0), F(2, 5), F(3, 5), F(4, 5), F(1)]

def inst(fam):
    cats = INST[fam]["categories"]; ids = [s["id"] for s in cats]
    e = {s["id"]: 100 * (1 - F(s["correct_mean"]).limit_denominator(10**6) / INST[fam]["n_tasks"]) for s in cats}
    t = {s["id"]: F(int(s["t"])) for s in cats}
    return ids, e, t, F(INST[fam]["baseline_tokens"])

def E_of(S, e, b):
    if not S: return F(0)
    es = [e[i] for i in S]; return (1 - b) * max(es) + b * sum(es)

def solve(ids, e, t, b, kind, bound):
    h = highspy.Highs(); h.setOptionValue("output_flag", False); h.setOptionValue("mip_rel_gap", 0.0); h.setOptionValue("mip_abs_gap", 0.0)
    n = len(ids); x = [h.addVariable(lb=0, ub=1) for _ in range(n)]; m = h.addVariable(lb=0, ub=highspy.kHighsInf)
    for k in range(n): h.changeColIntegrality(k, highspy.HighsVarType.kInteger)
    ef = [float(e[i]) for i in ids]; tf = [float(t[i]) for i in ids]; bf = float(b)
    for k in range(n): h.addConstr(m - ef[k] * x[k] >= 0)
    Eb = (1 - bf) * m + sum(ef[k] * x[k] for k in range(n)) * bf
    if kind == "tmeb": h.addConstr(Eb <= float(bound) + 1e-9); h.maximize(sum(tf[k] * x[k] for k in range(n)))
    else: h.addConstr(sum(tf[k] * x[k] for k in range(n)) >= float(bound) - 1e-9); h.minimize(Eb)
    assert h.getModelStatus() == highspy.HighsModelStatus.kOptimal
    sol = h.getSolution().col_value
    return tuple(ids[k] for k in range(n) if sol[k] > 0.5)

all_rows = []; fr_rows = []; knee_rows = []; verify = {"points": 0, "ok": 0}
for fam in FAMS:
    ids, e, t, base = inst(fam); n = len(ids)
    subsets = []
    for mask in range(1 << n):
        S = tuple(ids[k] for k in range(n) if mask >> k & 1)
        subsets.append((S, sum(t[i] for i in S)))
    for b in BETAS:
        pts = [(S, T, E_of(S, e, b)) for S, T in subsets]
        for S, T, E in pts:
            all_rows.append([fam, f"{float(b):g}", "+".join(S) or "(empty)", len(S), int(T), f"{float(100*T/base):.4f}", f"{float(E):.4f}"])
        # Pareto: maximal T for each E, and E strictly increasing with T (nondominated)
        pts.sort(key=lambda p: (p[2], -p[1], len(p[0])))
        front = []; bestT = F(-1)
        for S, T, E in pts:
            if T > bestT:
                front.append((S, T, E)); bestT = T
        # knee: max distance from chord in normalized coordinates (Kneedle-style difference curve)
        Emin, Emax = front[0][2], front[-1][2]; Tmin, Tmax = front[0][1], front[-1][1]
        best, knee = None, None
        for S, T, E in front:
            en = (E - Emin) / (Emax - Emin); tn = (T - Tmin) / (Tmax - Tmin)
            d = tn - en
            if best is None or d > best: best, knee = d, (S, T, E)
        # MILP verification of every frontier point
        okc = 0
        for S, T, E in front:
            Sm = solve(ids, e, t, b, "tmeb", E); ok1 = sum(t[i] for i in Sm) == T and E_of(Sm, e, b) <= E
            Se = solve(ids, e, t, b, "emtt", T); ok2 = E_of(Se, e, b) == E and sum(t[i] for i in Se) >= T
            okc += (ok1 and ok2)
        verify["points"] += len(front); verify["ok"] += okc
        for k, (S, T, E) in enumerate(front):
            fr_rows.append([fam, f"{float(b):g}", k, "+".join(S) or "(empty)", len(S), int(T), f"{float(100*T/base):.4f}", f"{float(E):.4f}", "knee" if (S, T, E) == knee else ""])
        kS, kT, kE = knee
        knee_rows.append([fam, f"{float(b):g}", len(front), "+".join(kS), f"{float(100*kT/base):.2f}", f"{float(kE):.2f}", f"{float(best):.4f}", f"{float(100*front[-1][1]/base):.2f}", f"{float(front[-1][2]):.2f}"])
        print(f"[frontier] {fam} beta={float(b):g}: {len(front)} nondominated points, MILP-verified {okc}/{len(front)}; knee {'+'.join(kS)} T={float(100*kT/base):.2f}% E={float(kE):.2f} pp")
with open(f"{OUT}/all_subsets.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["model_family", "beta", "subset", "size", "tokens_removed", "reduction_pct", "predicted_error_pp"]); w.writerows(all_rows)
with open(f"{OUT}/pareto_frontiers.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["model_family", "beta", "index", "subset", "size", "tokens_removed", "reduction_pct", "predicted_error_pp", "knee"]); w.writerows(fr_rows)
with open(f"{OUT}/knees.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["model_family", "beta", "frontier_points", "knee_subset", "knee_reduction_pct", "knee_error_pp", "knee_distance", "max_reduction_pct", "max_error_pp"]); w.writerows(knee_rows)
json.dump(verify, open(f"{OUT}/frontier_verification.json", "w"))
print(f"[frontier] subsets enumerated: {len(all_rows)} (4 models x 5 beta x 2048); frontier points MILP-verified {verify['ok']}/{verify['points']}; model calls: 0")
