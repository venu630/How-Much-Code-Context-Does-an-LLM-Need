#!/usr/bin/env python3
# PORTED 2026-11-21 from heuristics_bench95_v1/scripts/select_budgets_bench95.py onto the per-model solved sets (N per model); changes: ROOT and the N in e_i.
"""Stage 5: frontier-derived selection of 5 common TMEB error budgets and 5 common EMTT token targets.
Rule (uses only predicted frontiers of frontier/pareto_frontiers.csv, i.e. ablation-derived errors):
  reference beta = 0.6 (central grid value); frontier restricted to the meaningful range E <= 100 pp;
  R_m = largest reduction on that frontier; tier budgets per model = smallest frontier error reaching
  q*R_m for q in {0.2, 0.5, 0.75} plus the knee (max normalized distance from the chord);
  common budget = ceil(median over the four models); common target_k = ceil(median_m T*_m(budget_k)).
Then: exact MILP solutions at the common budgets/targets for all models and all five betas, distinctness
and feasibility checks, heuristic (Section 3) agreement on the new grid, and the rule's output under the
other betas (sensitivity)."""
import csv, json, math, os, statistics as st, sys
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import highspy
C = "<SERVER_ROOT>"
ROOT = C + "/heuristics_permodel_bench_v1"; OUT = ROOT + "/budget_selection"; os.makedirs(OUT, exist_ok=True)
INST = json.load(open(ROOT + "/inputs/instance_data.json"))
FAMS = ["qwen", "claude", "gpt", "glm"]; BETAS = ["0", "0.4", "0.6", "0.8", "1"]; BREF = "0.6"
QS = [F(1, 5), F(1, 2), F(3, 4)]
fr = {}
for r in csv.DictReader(open(ROOT + "/frontier/pareto_frontiers.csv")):
    fr.setdefault((r["model_family"], r["beta"]), []).append((F(r["predicted_error_pp"]), F(r["reduction_pct"]), r["subset"]))
def trunc(f, b): return [p for p in fr[(f, b)] if p[0] <= 100]
def knee(pts):
    E0, E1 = pts[0][0], pts[-1][0]; T0, T1 = pts[0][1], pts[-1][1]
    return max(pts, key=lambda p: (p[1] - T0) / (T1 - T0) - (p[0] - E0) / (E1 - E0))
def Eq(pts, q):
    R = pts[-1][1]; return next(p for p in pts if p[1] >= q * R)
def Tstar(pts, E):
    c = [p for p in pts if p[0] <= E]; return max(c, key=lambda p: p[1]) if c else (F(0), F(0), "(empty)")
def Estar(pts, T):
    c = [p for p in pts if p[1] >= T]; return min(c, key=lambda p: p[0]) if c else None
def ceil_med(vals): return math.ceil(st.median([float(v) for v in vals]))

# ---- rule under each beta (reference = 0.6; the others as sensitivity)
rule = {}
for b in BETAS:
    if b == "0": continue   # beta=0 frontier has only 11-12 points; reported in the sensitivity table but not used
    tiers = {}
    for q in QS: tiers[f"q{float(q):g}"] = [Eq(trunc(f, b), q) for f in FAMS]
    tiers["knee"] = [knee(trunc(f, b)) for f in FAMS]
    names = ["q0.2", "knee", "q0.5", "q0.75"]
    budgets = {n: ceil_med([tiers[n][k][0] for k in range(4)]) for n in names}
    targets = {n: ceil_med([Tstar(trunc(f, b), F(budgets[n]))[1] for f in FAMS]) for n in names}
    rule[b] = {"tiers": {n: [(float(p[0]), float(p[1]), p[2]) for p in tiers[n]] for n in names}, "budgets": budgets, "targets": targets,
               "R": {f: float(trunc(f, b)[-1][1]) for f in FAMS}}
    print(f"[rule] beta={b}: budgets {[budgets[n] for n in names]} targets {[targets[n] for n in names]}")
ref = rule[BREF]; names_all = ["q0.2", "knee", "q0.5", "q0.75"]
# Per-model sets: a tier whose budget or target coincides with an earlier tier's is dropped (it would select the same
# configurations); the dropped tiers and their values are recorded. Tiers are kept in increasing order of budget.
names = []; dropped = {}
for n in sorted(names_all, key=lambda n: (ref["budgets"][n], names_all.index(n))):
    if any(ref["budgets"][n] == ref["budgets"][k] or ref["targets"][n] == ref["targets"][k] for k in names):
        dropped[n] = {"budget_pp": ref["budgets"][n], "target_pct": ref["targets"][n], "reason": "coincides with tier " + next(k for k in names if ref["budgets"][n] == ref["budgets"][k] or ref["targets"][n] == ref["targets"][k])}
    else: names.append(n)
B = [ref["budgets"][n] for n in names]; T = [ref["targets"][n] for n in names]
assert B == sorted(B) and len(set(B)) == len(B) and T == sorted(T) and len(set(T)) == len(T), (B, T)
print(f"[rule] reference beta={BREF}: kept tiers {names} -> budgets {B} targets {T}; dropped {dropped}")
json.dump({"reference_beta": BREF, "tier_names": names, "tier_names_all": names_all, "dropped_tiers": dropped, "budgets_pp": B, "targets_pct": T, "rule": rule}, open(f"{OUT}/selected_budgets.json", "w"), indent=1)
with open(f"{OUT}/tiers_reference_beta.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["tier", "qwen_E", "qwen_T", "qwen_set", "claude_E", "claude_T", "claude_set", "gpt_E", "gpt_T", "gpt_set", "glm_E", "glm_T", "glm_set", "median_E", "budget_pp", "target_pct"])
    for n in names_all:
        row = [n]
        for k in range(4): row += [f"{ref['tiers'][n][k][0]:.2f}", f"{ref['tiers'][n][k][1]:.2f}", ref["tiers"][n][k][2]]
        row += [f"{st.median([ref['tiers'][n][k][0] for k in range(4)]):.2f}", ref["budgets"][n], ref["targets"][n]]; w.writerow(row)
with open(f"{OUT}/sensitivity_other_betas.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["beta"] + [f"budget_{n}" for n in names_all] + [f"target_{n}" for n in names_all])
    for b in ["0.4", "0.6", "0.8", "1"]: w.writerow([b] + [rule[b]["budgets"][n] for n in names_all] + [rule[b]["targets"][n] for n in names_all])

# ---- exact solutions at the common budgets/targets, all models x all betas (from the enumerated frontiers)
def inst(fam):
    cats = INST[fam]["categories"]; return F(INST[fam]["baseline_tokens"]), {s["id"]: F(int(s["t"])) for s in cats}
sol_rows = []; distinct = {}
for f in FAMS:
    base, t = inst(f); sum_t = 100 * sum(t.values()) / base
    for b in BETAS:
        pts = fr[(f, b)]
        setsB = []; setsT = []
        for n, E in zip(names, B):
            p = Tstar(pts, F(E)); setsB.append(p[2])
            sol_rows.append([f, b, "TMEB", n, E, p[2], f"{float(p[1]):.2f}", f"{float(p[0]):.2f}", "yes" if p[2] != "(empty)" else "EMPTY"])
        for n, Tt in zip(names, T):
            p = Estar(pts, F(Tt)); feas = p is not None; setsT.append(p[2] if feas else "INFEASIBLE")
            sol_rows.append([f, b, "EMTT", n, Tt, p[2] if feas else "INFEASIBLE", f"{float(p[1]):.2f}" if feas else "", f"{float(p[0]):.2f}" if feas else "", "yes" if feas else "NO"])
        distinct[(f, b)] = (len(set(setsB)), len(set(setsT)), "(empty)" in setsB, "INFEASIBLE" in setsT)
    print(f"[check] {f}: sum t_i = {float(sum_t):.2f}% >= max target {max(T)}%: {float(sum_t) >= max(T)}; distinct (TMEB,EMTT) sets per beta: " + ", ".join(f"beta {b}: {distinct[(f,b)][0]}/{len(names)},{distinct[(f,b)][1]}/{len(names)}" for b in BETAS))
with open(f"{OUT}/solutions_at_selected_budgets.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["model_family", "beta", "problem", "tier", "level", "optimal_set", "reduction_pct", "predicted_error_pp", "feasible_nonempty"]); w.writerows(sol_rows)

# ---- heuristics of Section 3 on the new grid, compared with the exact optimum (import the runner's Instance class)
sys.argv = [sys.argv[0]]
import importlib.util
spec = importlib.util.spec_from_file_location("rh", ROOT + "/scripts/run_heuristics_permodel.py"); rh = importlib.util.module_from_spec(spec); spec.loader.exec_module(rh)
agree = []
for f in FAMS:
    I = rh.Instance(f); base, t = inst(f)
    for b in BETAS:
        pts = fr[(f, b)]; bb = float(b)
        for n, E in zip(names, B):
            S = I.tmeb(bb, float(E)); opt = Tstar(pts, F(E))
            agree.append([f, b, "TMEB", n, E, "+".join(S) or "(empty)", opt[2], f"{100*I.T(S)/I.base:.2f}", f"{float(opt[1]):.2f}", abs(100 * I.T(S) / I.base - float(opt[1])) < 1e-3])
        for n, Tt in zip(names, T):
            S = I.emtt2(bb, I.base * Tt / 100.0); opt = Estar(pts, F(Tt))
            agree.append([f, b, "EMTT_2", n, Tt, "+".join(S) or "(empty)", opt[2], f"{I.E(S, bb):.2f}", f"{float(opt[0]):.2f}", abs(I.E(S, bb) - float(opt[0])) < 1e-3])
with open(f"{OUT}/heuristics_on_selected_grid.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["model_family", "beta", "problem", "tier", "level", "heuristic_set", "optimal_set", "heuristic_objective", "optimal_objective", "tie_adjusted_agree"]); w.writerows(agree)
for kind in ["TMEB", "EMTT_2"]:
    rows = [r for r in agree if r[2] == kind]
    print(f"[heur-grid] {kind}: strict {sum(1 for r in rows if r[5]==r[6])}/{len(rows)}, tie-adjusted {sum(1 for r in rows if r[9])}/{len(rows)}")
print("[select] budgets (pp):", B, "targets (%):", T, "| model calls: 0")
