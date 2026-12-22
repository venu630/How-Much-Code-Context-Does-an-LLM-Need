#!/usr/bin/env python3
"""Budget-aware selection of beta (failure-union estimate) on the common-95 set, TMEB, one model family.
usage: beta_selection_bench95_tmeb.py <qwen|claude|gpt|glm>
Inputs (laptop copies of the server artefacts):
  e_i, t_i   heuristics_bench95/server/inputs/<fam>_strategy_inputs.csv  (Table-10 basis: Qwen run 1, GLM run 2, Claude/GPT 10-run mean)
  F_i^r      ablation_reps_results/unit_verdicts.csv (per-run correctness pattern of every unit; runs used = the Table-10 basis)
  S_beta     heuristics_bench95/server/results/<fam>_tmeb_heuristic_results.csv (Ceiling-Sweep Greedy, Section 3.1)
  empirical  empirical_bench95/server/results/empirical_error_per_configuration.csv (Section 5.1)
E_hat(S) = mean over the basis runs r of 100 |U_{i in S} F_i^r| / N  (a single run for Qwen and GLM).
Outputs: beta_selection_bench95/results/<fam>/*.csv + summary.json. No model calls."""
import csv, json, pathlib, sys, statistics as st
ROOT = pathlib.Path(__file__).resolve().parents[2]
FAM = sys.argv[1]; assert FAM in ("qwen", "claude", "gpt", "glm")
OUT = ROOT / "beta_selection_bench95/results" / FAM; OUT.mkdir(parents=True, exist_ok=True)
N = 95; EPS = 1e-9
BUDGETS = [5.0, 7.0, 11.0, 19.0, 41.0, 71.0]
GRID_PAPER = [0.0, 0.4, 0.6, 0.8, 1.0]; GRID_FINE = [round(0.1 * k, 1) for k in range(11)]
RUNS = {"qwen": [0], "glm": [1], "claude": list(range(10)), "gpt": list(range(10))}[FAM]   # 0-based run indices into the pattern
# ---- e_i, t_i
inp = list(csv.DictReader(open(ROOT / f"heuristics_bench95/server/inputs/{FAM}_strategy_inputs.csv"))); assert len(inp) == 11
STRAT = [{"id": f"{int(r['Category']):02d}", "name": r["Name"], "e": float(r["Error (e_i) pp"]), "t": float(r["Token reduction (t_i)"]), "tpct": float(r["Token reduction %"]), "runs": r.get("runs", "")} for r in inp]
BY_ID = {s["id"]: s for s in STRAT}
BASELINE_TOKENS = round(sum(s["t"] for s in STRAT) / sum(s["tpct"] for s in STRAT) * 100)
def E_beta(ids, beta):
    if not ids: return 0.0
    es = [BY_ID[i]["e"] for i in ids]; return (1.0 - beta) * max(es) + beta * sum(es)
def T_of(ids): return sum(BY_ID[i]["t"] for i in ids)
def Tpct(ids): return 100.0 * T_of(ids) / BASELINE_TOKENS
# ---- F_i^r from the per-run unit verdicts
F = {r: {f"{c:02d}": set() for c in range(1, 12)} for r in RUNS}; tasks = set()
for row in csv.DictReader(open(ROOT / "ablation_reps_results/unit_verdicts.csv")):
    if row["model_family"] != FAM: continue
    cid = row["ablation_variant"][:2]; pat = row["pattern"]; tasks.add(row["task_id"])
    assert len(pat) == int(row["n_runs"]) >= max(RUNS) + 1
    for r in RUNS:
        if pat[r] != "1": F[r][cid].add(row["task_id"])
assert len(tasks) == N
for c in BY_ID:   # the e_i of the inputs must be the mean over the basis runs of |F_i^r|/N
    e_runs = st.mean(100.0 * len(F[r][c]) / N for r in RUNS)
    assert abs(e_runs - BY_ID[c]["e"]) < 5e-3, (c, e_runs, BY_ID[c]["e"])
def E_hat(ids):
    if not ids: return 0.0, 0.0
    sizes = [len(set().union(*(F[r][i] for i in ids))) for r in RUNS]
    return 100.0 * st.mean(sizes) / N, st.mean(sizes)
# ---- Ceiling-Sweep Greedy (verbatim from the Section 3 scripts)
def tmeb(beta, budget):
    if beta == 0.0: return sorted(s["id"] for s in STRAT if s["e"] <= budget + EPS)
    order = sorted(STRAT, key=lambda s: (s["e"], s["id"])); k = len(order)
    pi = sorted(range(k), key=lambda p: (-(order[p]["t"] / order[p]["e"]) if order[p]["e"] > 0 else float("-inf"), order[p]["id"]))
    best_S, best_T = [], 0.0
    for j in range(k):
        ej = order[j]["e"]
        if ej > budget + EPS: continue
        c0 = (budget - (1.0 - beta) * ej) / beta - ej
        S_fill, c = [order[j]["id"]], c0
        for p in pi:
            if p < j and order[p]["e"] <= c + EPS: S_fill.append(order[p]["id"]); c -= order[p]["e"]
        S_single, bt = [order[j]["id"]], -1.0
        for p in range(j):
            if order[p]["e"] <= c0 + EPS and order[p]["t"] > bt: bt, S_single = order[p]["t"], [order[j]["id"], order[p]["id"]]
        for cand in (S_fill, S_single):
            if T_of(cand) > best_T + EPS: best_T, best_S = T_of(cand), sorted(cand)
    return sorted(best_S)
norm = lambda x: "-" if x in ("-", "(empty)", "") else x
fmt = lambda ids: "+".join(ids) if ids else "-"
pub = {(float(r["beta"]), float(r["Error budget (pp)"])): r for r in csv.DictReader(open(ROOT / f"heuristics_bench95/server/results/{FAM}_tmeb_heuristic_results.csv"))}
emp = {(float(r["beta"]), float(r["Level"])): r for r in csv.DictReader(open(ROOT / "empirical_bench95/server/results/empirical_error_per_configuration.csv")) if r["Model"] == FAM and r["Problem"] == "TMEB"}
emp_by_set = {norm(r["Categories"]): r for r in emp.values()}
assert len(pub) == 30 and len(emp) == 30
for (b, E), r in pub.items():
    assert fmt(tmeb(b, E)) == norm(r["Selected categories"]), (b, E, fmt(tmeb(b, E)), r["Selected categories"])
    assert fmt(tmeb(b, E)) == norm(emp[(b, E)]["Categories"]), (b, E)
def emp_err(S):
    if not S: return 0.0
    r = emp_by_set.get(fmt(S)); return None if r is None else float(r["Empirical error (pp)"])
def run(grid, tag):
    cand_rows, chosen = [], []
    for E in BUDGETS:
        best = None
        for b in grid:
            S = tmeb(b, E); eh, U = E_hat(S); T = T_of(S); Eb = E_beta(S, b); ee = emp_err(S); keep = eh <= E + EPS
            cand_rows.append({"grid": tag, "budget": E, "beta": b, "S": fmt(S), "|S|": len(S), "E_beta": Eb, "E_hat": eh, "T_pct": Tpct(S), "T_tokens": int(T),
                              "retained": "yes" if keep else "no", "empirical_error": ee, "executed": "yes" if ee is not None else "no",
                              "discard_confirmed": "" if keep or ee is None else ("yes" if ee > E + EPS else "no")})
            if keep and (best is None or T > best[2] + EPS or (abs(T - best[2]) <= EPS and b > best[0])): best = (b, S, T)
        if best is None: chosen.append({"grid": tag, "budget": E, "beta_star": None, "S_star": "-", "|S|": 0}); continue
        b, S, T = best; eh, U = E_hat(S); Eb = E_beta(S, b); ee = emp_err(S)
        chosen.append({"grid": tag, "budget": E, "beta_star": b, "S_star": fmt(S), "|S|": len(S), "E_beta": Eb, "E_hat": eh, "T_pct": Tpct(S), "T_tokens": int(T), "union_failures_mean": U,
                       "empirical_error": ee, "executed": "yes" if ee is not None else "no", "emp_minus_formula": None if ee is None else ee - Eb, "emp_minus_hat": None if ee is None else ee - eh,
                       "emp_within_budget": None if ee is None else ("yes" if ee <= E + EPS else "no"),
                       "n_retained": sum(1 for r in cand_rows if r["grid"] == tag and r["budget"] == E and r["retained"] == "yes"),
                       "T_pct_beta1": Tpct(tmeb(1.0, E)), "T_pct_beta0": Tpct(tmeb(0.0, E))})
    return cand_rows, chosen
cand_p, chosen_p = run(GRID_PAPER, "paper"); cand_f, chosen_f = run(GRID_FINE, "fine")
def wcsv(path, rows):
    keys = []
    for r in rows:
        for k in r:
            if k not in keys: keys.append(k)
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader()
        for r in rows: w.writerow({k: ("" if r.get(k) is None else (f"{r[k]:.4f}" if isinstance(r[k], float) else r[k])) for k in keys})
wcsv(OUT / "candidates_paper_grid.csv", cand_p); wcsv(OUT / "candidates_fine_grid.csv", cand_f); wcsv(OUT / "chosen_paper_grid.csv", chosen_p); wcsv(OUT / "chosen_fine_grid.csv", chosen_f)
wcsv(OUT / "failure_sets.csv", [{"run_index": r, "category": c, "name": BY_ID[c]["name"], "n_fail": len(F[r][c]), "tasks": " ".join(sorted(F[r][c]))} for r in RUNS for c in sorted(F[r])])
json.dump({"family": FAM, "N": N, "baseline_tokens": BASELINE_TOKENS, "runs_used_0based": RUNS, "inputs_runs_column": sorted({s["runs"] for s in STRAT}), "grid_paper": GRID_PAPER, "grid_fine": GRID_FINE,
           "e": {s["id"]: s["e"] for s in STRAT}, "t": {s["id"]: s["t"] for s in STRAT}}, open(OUT / "summary.json", "w"), indent=1)
print(f"== {FAM}: runs used {RUNS}, inputs runs column {sorted({s['runs'] for s in STRAT})}, baseline tokens {BASELINE_TOKENS}")
for tag, ch in (("paper", chosen_p), ("fine", chosen_f)):
    print(f"--- grid {tag}")
    for r in ch:
        g = lambda k: r.get(k) if not isinstance(r.get(k), float) else round(r[k], 2)
        print(f"E={r['budget']:>4g} beta*={r['beta_star']} S*={r['S_star']:<30} E_beta={g('E_beta')} E_hat={g('E_hat')} T%={g('T_pct')} (b1 {g('T_pct_beta1')}) emp={g('empirical_error')} within={r.get('emp_within_budget')} executed={r.get('executed')} retained={r.get('n_retained')}")
