#!/usr/bin/env python3
"""Budget-aware selection of beta (failure-union estimate) on the common-95 set, EMTT, one model family.
usage: beta_selection_bench95_emtt.py <qwen|claude|gpt|glm>
Mirror of beta_selection_bench95_tmeb.py with the objective exchanged: among the five EMTT_2 selections S_beta that
reach the token target tau, keep the one with the lowest failure-union estimate E_hat (larger beta on a tie).
Inputs (laptop copies of the server artefacts):
  e_i, t_i   heuristics_bench95/server/inputs/<fam>_strategy_inputs.csv  (Table-10 basis: Qwen run 1, GLM run 2, Claude/GPT 10-run mean)
  F_i^r      ablation_reps_results/unit_verdicts.csv (per-run correctness pattern of every unit; runs used = the Table-10 basis)
  S_beta     heuristics_bench95/server/results/<fam>_emtt_heuristic_results.csv (EMTT_2, Section 3.1), reproduced here and asserted
  empirical  empirical_bench95/server/results/<fam>_final_results_emtt.csv (Section 5.1: measured error and token reduction)
E_hat(S) = mean over the basis runs r of 100 |U_{i in S} F_i^r| / N  (a single run for Qwen and GLM).
Outputs: beta_selection_bench95/results/<fam>/emtt_*.csv + emtt_summary.json. No model calls."""
import csv, json, pathlib, sys, statistics as st
ROOT = pathlib.Path(__file__).resolve().parents[2]
FAM = sys.argv[1]; assert FAM in ("qwen", "claude", "gpt", "glm")
OUT = ROOT / "beta_selection_bench95/results" / FAM; OUT.mkdir(parents=True, exist_ok=True)
N = 95; EPS = 1e-9
TARGETS = [3.0, 7.0, 14.0, 18.0, 33.0, 48.0]
GRID_PAPER = [0.0, 0.4, 0.6, 0.8, 1.0]; GRID_FINE = [round(0.1 * k, 1) for k in range(11)]
RUNS = {"qwen": [0], "glm": [1], "claude": list(range(10)), "gpt": list(range(10))}[FAM]
# ---- e_i, t_i (identical to the TMEB script)
inp = list(csv.DictReader(open(ROOT / f"heuristics_bench95/server/inputs/{FAM}_strategy_inputs.csv"))); assert len(inp) == 11
STRAT = [{"id": f"{int(r['Category']):02d}", "name": r["Name"], "e": float(r["Error (e_i) pp"]), "t": float(r["Token reduction (t_i)"]), "tpct": float(r["Token reduction %"]), "runs": r.get("runs", "")} for r in inp]
BY_ID = {s["id"]: s for s in STRAT}
INST = json.load(open(ROOT / "heuristics_bench95/server/inputs/instance_data.json"))[FAM]
BASELINE_TOKENS = INST["baseline_tokens"]
for s in STRAT:   # the inputs and the instance data must agree
    c = next(c for c in INST["categories"] if c["id"] == s["id"]); assert abs(c["e"] - s["e"]) < 5e-3 and abs(c["t"] - s["t"]) < 0.5, s["id"]
def E_beta(ids, beta):
    if not ids: return 0.0
    es = [BY_ID[i]["e"] for i in ids]; return (1.0 - beta) * max(es) + beta * sum(es)
def T_of(ids): return sum(BY_ID[i]["t"] for i in ids)
def Tpct(ids): return 100.0 * T_of(ids) / BASELINE_TOKENS
# ---- F_i^r from the per-run unit verdicts (identical to the TMEB script)
F = {r: {f"{c:02d}": set() for c in range(1, 12)} for r in RUNS}; tasks = set()
for row in csv.DictReader(open(ROOT / "ablation_reps_results/unit_verdicts.csv")):
    if row["model_family"] != FAM: continue
    cid = row["ablation_variant"][:2]; pat = row["pattern"]; tasks.add(row["task_id"])
    assert len(pat) == int(row["n_runs"]) >= max(RUNS) + 1
    for r in RUNS:
        if pat[r] != "1": F[r][cid].add(row["task_id"])
assert len(tasks) == N
for c in BY_ID:
    e_runs = st.mean(100.0 * len(F[r][c]) / N for r in RUNS)
    assert abs(e_runs - BY_ID[c]["e"]) < 5e-3, (c, e_runs, BY_ID[c]["e"])
def E_hat(ids):
    if not ids: return 0.0, 0.0
    sizes = [len(set().union(*(F[r][i] for i in ids))) for r in RUNS]
    return 100.0 * st.mean(sizes) / N, st.mean(sizes)
# ---- EMTT_2 (verbatim from heuristics_bench95/run_heuristics_bench95.py: Marginal-Cost Greedy Covering + cleanup + swap pass)
def cleanup(S, beta, Tt):
    S = list(S)
    for cid in sorted(list(S), key=lambda i: (-BY_ID[i]["e"], i)):
        trial = [x for x in S if x != cid]
        if T_of(trial) >= Tt - EPS and E_beta(trial, beta) < E_beta(S, beta) - EPS: S = trial
    return sorted(S)
def emtt_greedy(beta, Tt):
    if T_of([s["id"] for s in STRAT]) < Tt - EPS: return None
    if beta == 0.0:
        S, tau = [], 0.0
        for s in sorted(STRAT, key=lambda s: (s["e"], s["id"])):
            if tau >= Tt - EPS: break
            S.append(s["id"]); tau += s["t"]
    else:
        S, tau, m = [], 0.0, 0.0
        while tau < Tt - EPS:
            best = None
            for s in STRAT:
                if s["id"] in S: continue
                d = beta * s["e"] + (1.0 - beta) * max(0.0, s["e"] - m); g = min(s["t"], Tt - tau)
                rho = float("inf") if g <= 0 else d / g; key = (rho, s["e"], s["id"])
                if best is None or key < best[0]: best = (key, s)
            star = best[1]; S.append(star["id"]); tau += star["t"]; m = max(m, star["e"])
    return cleanup(S, beta, Tt)
def emtt2(beta, Tt):
    S = emtt_greedy(beta, Tt)
    if S is None: return None
    ids = [s["id"] for s in STRAT]
    while True:
        best, bestE = S, E_beta(S, beta)
        for i in S:
            for j in ids:
                if j in S: continue
                Sp = cleanup(sorted([x for x in S if x != i] + [j]), beta, Tt)
                if T_of(Sp) >= Tt - EPS and E_beta(Sp, beta) < bestE - EPS: best, bestE = Sp, E_beta(Sp, beta)
        if best == S: break
        S = best
    return sorted(S)
norm = lambda x: "-" if x in ("-", "(empty)", "") else x
fmt = lambda ids: "+".join(ids) if ids else "-"
pub = {(float(r["beta"]), float(r["Token target %"])): r for r in csv.DictReader(open(ROOT / f"heuristics_bench95/server/results/{FAM}_emtt_heuristic_results.csv"))}
emp = {(float(r["beta"]), float(r["Token target (%)"])): r for r in csv.DictReader(open(ROOT / f"empirical_bench95/server/results/{FAM}_final_results_emtt.csv"))}
emp_by_set = {norm(r["Categories"]): r for r in emp.values()}
assert len(pub) == 30 and len(emp) == 30
for (b, P), r in pub.items():
    Tt = BASELINE_TOKENS * P / 100.0; S = emtt2(b, Tt)
    assert fmt(S) == norm(r["Selected categories"]), (b, P, fmt(S), r["Selected categories"])
    assert fmt(S) == norm(emp[(b, P)]["Categories"]), (b, P)
    assert abs(float(r["Achieved token reduction %"]) - Tpct(S)) < 5e-3 and abs(float(r["Predicted combined error (pp)"]) - E_beta(S, b)) < 5e-3
def emp_rec(S):
    r = emp_by_set.get(fmt(S))
    if r is None: return None
    return {"err": float(r["Empirical Error"]), "tpct": float(r["Empirical Token %"]), "meets": r["Empirical reduction meets target"]}
def run(grid, tag):
    cand_rows, chosen = [], []
    for P in TARGETS:
        Tt = BASELINE_TOKENS * P / 100.0; best = None
        for b in grid:
            S = emtt2(b, Tt); eh, U = E_hat(S); T = T_of(S); Eb = E_beta(S, b); er = emp_rec(S); feasible = T >= Tt - EPS
            cand_rows.append({"grid": tag, "target": P, "beta": b, "S": fmt(S), "|S|": len(S), "E_beta": Eb, "E_hat": eh, "T_pct": Tpct(S), "T_tokens": int(T),
                              "feasible": "yes" if feasible else "no", "empirical_error": None if er is None else er["err"], "empirical_T_pct": None if er is None else er["tpct"],
                              "empirical_meets_target": None if er is None else ("yes" if er["tpct"] >= P - EPS else "no"), "executed": "yes" if er is not None else "no"})
            if feasible and (best is None or eh < best[2] - EPS or (abs(eh - best[2]) <= EPS and b > best[0])): best = (b, S, eh)
        if best is None: chosen.append({"grid": tag, "target": P, "beta_star": None, "S_star": "-", "|S|": 0}); continue
        b, S, eh = best; U = E_hat(S)[1]; Eb = E_beta(S, b); er = emp_rec(S)
        rows_t = [r for r in cand_rows if r["grid"] == tag and r["target"] == P]
        # lowest measured error among the executed candidates that meet the target when measured
        ok = [r for r in rows_t if r["executed"] == "yes" and r["empirical_meets_target"] == "yes"]
        best_meas = min((r["empirical_error"] for r in ok), default=None)
        chosen.append({"grid": tag, "target": P, "beta_star": b, "S_star": fmt(S), "|S|": len(S), "E_beta": Eb, "E_hat": eh, "T_pct": Tpct(S), "T_tokens": int(T_of(S)), "union_failures_mean": U,
                       "empirical_error": None if er is None else er["err"], "empirical_T_pct": None if er is None else er["tpct"], "executed": "yes" if er is not None else "no",
                       "emp_minus_formula": None if er is None else er["err"] - Eb, "emp_minus_hat": None if er is None else er["err"] - eh,
                       "emp_meets_target": None if er is None else ("yes" if er["tpct"] >= P - EPS else "no"),
                       "n_feasible": sum(1 for r in rows_t if r["feasible"] == "yes"),
                       "E_hat_beta1": E_hat(emtt2(1.0, Tt))[0], "E_hat_beta0": E_hat(emtt2(0.0, Tt))[0],
                       "emp_error_beta1": emp_rec(emtt2(1.0, Tt))["err"], "emp_error_beta0": emp_rec(emtt2(0.0, Tt))["err"],
                       "emp_meets_beta1": emp_rec(emtt2(1.0, Tt))["meets"], "emp_meets_beta0": emp_rec(emtt2(0.0, Tt))["meets"],
                       "lowest_measured_among_meeting": None if (er is None or best_meas is None) else ("yes" if (er["tpct"] >= P - EPS and abs(er["err"] - best_meas) < 1e-6) else "no"),
                       "distinct_sets": len({r["S"] for r in rows_t})})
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
wcsv(OUT / "emtt_candidates_paper_grid.csv", cand_p); wcsv(OUT / "emtt_candidates_fine_grid.csv", cand_f); wcsv(OUT / "emtt_chosen_paper_grid.csv", chosen_p); wcsv(OUT / "emtt_chosen_fine_grid.csv", chosen_f)
json.dump({"family": FAM, "N": N, "baseline_tokens": BASELINE_TOKENS, "runs_used_0based": RUNS, "grid_paper": GRID_PAPER, "grid_fine": GRID_FINE, "targets": TARGETS,
           "e": {s["id"]: s["e"] for s in STRAT}, "t": {s["id"]: s["t"] for s in STRAT}}, open(OUT / "emtt_summary.json", "w"), indent=1)
print(f"== {FAM}: runs used {RUNS}, baseline tokens {BASELINE_TOKENS}")
for tag, ch in (("paper", chosen_p), ("fine", chosen_f)):
    print(f"--- grid {tag}")
    for r in ch:
        g = lambda k: r.get(k) if not isinstance(r.get(k), float) else round(r[k], 2)
        print(f"tau={r['target']:>4g} beta*={r['beta_star']} S*={r['S_star']:<28} E_beta={g('E_beta')} E_hat={g('E_hat')} (b1 {g('E_hat_beta1')} b0 {g('E_hat_beta0')}) T%={g('T_pct')} emp_err={g('empirical_error')} (b1 {g('emp_error_beta1')} b0 {g('emp_error_beta0')}) empT%={g('empirical_T_pct')} meets={r.get('emp_meets_target')} best={r.get('lowest_measured_among_meeting')} sets={r.get('distinct_sets')}")
