#!/usr/bin/env python3
"""
benchmark_runtime.py -- wall-clock cost of solving TMEB and EMTT exactly
(MILP, HiGHS via scipy.optimize.milp) against the two greedy heuristics of
run_heuristics.py.

Two experiments:
  (A) the four real instances (k=11), all 5 beta x 5 constraint levels each,
      for 200 configurations in total;
  (B) a synthetic scaling study, k = 11..120, on uncorrelated and on
      strongly correlated (t_i proportional to e_i) instances.

The heuristic implementations are copied verbatim from run_heuristics.py so
that what is timed is exactly what produced the results in the paper.

Writes results/runtime/runtime_instances.csv and runtime_scaling.csv.
Regenerate rather than editing the LaTeX tables by hand.
"""
import csv, os, time, statistics, random, platform, sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
import scipy

EPS     = 1e-9
BETAS   = [0.0, 0.4, 0.61, 0.8, 1.0]
BUDGETS = [5.0, 10.0, 20.0, 30.0, 60.0]          # pp
TARGETS = [2.0, 5.0, 10.0, 20.0, 30.0]           # % of baseline tokens
BASE    = {"qwen": 54976, "claude": 68472, "gpt": 55011, "glm": 54355}
REPS    = 25
ROOT    = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(model):
    path = os.path.join(ROOT, "results", model, f"{model}_strategy_inputs.csv")
    with open(path) as f:
        return [{"id": r["Category"], "e": float(r["Error (e_i) pp"]),
                 "t": float(r["Token reduction (t_i)"])} for r in csv.DictReader(f)]


# ------------------------------------------------------------------ heuristics
def E_beta(S, beta, D):
    if not S:
        return 0.0
    es = [D[i]["e"] for i in S]
    return (1.0 - beta) * max(es) + beta * sum(es)


def T_of(S, D):
    return sum(D[i]["t"] for i in S)


def tmeb(beta, budget, STRAT, D):
    """Algorithm 1: Ceiling-Sweep Greedy."""
    if beta == 0.0:
        return sorted(s["id"] for s in STRAT if s["e"] <= budget + EPS)
    order = sorted(STRAT, key=lambda s: (s["e"], s["id"]))
    k = len(order)
    pi = sorted(range(k), key=lambda p: (-order[p]["t"] / order[p]["e"], order[p]["id"]))
    best_S, best_T = [], 0.0
    for j in range(k):
        ej = order[j]["e"]
        if ej > budget + EPS:
            continue
        c0 = (budget - (1.0 - beta) * ej) / beta - ej
        S_fill, c = [order[j]["id"]], c0
        for p in pi:
            if p < j and order[p]["e"] <= c + EPS:
                S_fill.append(order[p]["id"]); c -= order[p]["e"]
        S_single, bt = [order[j]["id"]], -1.0
        for p in range(j):
            if order[p]["e"] <= c0 + EPS and order[p]["t"] > bt:
                bt, S_single = order[p]["t"], [order[j]["id"], order[p]["id"]]
        for cand in (S_fill, S_single):
            if T_of(cand, D) > best_T + EPS:
                best_T, best_S = T_of(cand, D), sorted(cand)
    return sorted(best_S)


def emtt(beta, target, STRAT, D):
    """Algorithm 2: Marginal-Cost Greedy Covering."""
    if T_of([s["id"] for s in STRAT], D) < target - EPS:
        return None
    if beta == 0.0:
        S, tau = [], 0.0
        for s in sorted(STRAT, key=lambda s: (s["e"], s["id"])):
            if tau >= target - EPS:
                break
            S.append(s["id"]); tau += s["t"]
    else:
        S, tau, m = [], 0.0, 0.0
        while tau < target - EPS:
            best = None
            for s in STRAT:
                if s["id"] in S:
                    continue
                d = beta * s["e"] + (1.0 - beta) * max(0.0, s["e"] - m)
                g = min(s["t"], target - tau)
                rho = float("inf") if g <= 0 else d / g
                key = (rho, s["e"], s["id"])
                if best is None or key < best[0]:
                    best = (key, s)
            star = best[1]
            S.append(star["id"]); tau += star["t"]; m = max(m, star["e"])
    for cid in sorted(list(S), key=lambda i: (-D[i]["e"], i)):
        trial = [x for x in S if x != cid]
        if T_of(trial, D) >= target - EPS and E_beta(trial, beta, D) < E_beta(S, beta, D) - EPS:
            S = trial
    return sorted(S)


# ----------------------------------------------------------------------- MILP
# Variables [x_1..x_k, m].  The anchor max_{i in S} e_i is linearised by
# m >= e_i x_i for every i; because E_beta is increasing in m and is either
# minimised (EMTT) or bounded above (TMEB), m is driven to the true maximum.
def _anchor_rows(k, e):
    A = np.zeros((k, k + 1))
    for i in range(k):
        A[i, i] = -e[i]; A[i, k] = 1.0
    return A


def _common(k):
    integrality = np.concatenate([np.ones(k), [0]])
    bounds = Bounds(np.zeros(k + 1), np.concatenate([np.ones(k), [np.inf]]))
    return integrality, bounds


def milp_tmeb(beta, budget, STRAT):
    k = len(STRAT)
    e = np.array([s["e"] for s in STRAT]); t = np.array([s["t"] for s in STRAT])
    c = np.concatenate([-t, [0.0]])                                   # max sum t_i x_i
    cons = [LinearConstraint(np.concatenate([beta * e, [1 - beta]])[None, :], -np.inf, budget),
            LinearConstraint(_anchor_rows(k, e), 0, np.inf)]
    integrality, bounds = _common(k)
    return milp(c=c, constraints=cons, integrality=integrality, bounds=bounds)


def milp_emtt(beta, target, STRAT):
    k = len(STRAT)
    e = np.array([s["e"] for s in STRAT]); t = np.array([s["t"] for s in STRAT])
    c = np.concatenate([beta * e, [1 - beta]])                        # min E_beta
    cons = [LinearConstraint(np.concatenate([t, [0.0]])[None, :], target, np.inf),
            LinearConstraint(_anchor_rows(k, e), 0, np.inf)]
    integrality, bounds = _common(k)
    return milp(c=c, constraints=cons, integrality=integrality, bounds=bounds)


# ------------------------------------------------------------------- timing
def med(fn, reps):
    ts = []
    for _ in range(reps):
        t0 = time.perf_counter(); fn(); ts.append(time.perf_counter() - t0)
    return statistics.median(ts)


def synth(k, rng, correlated):
    S = []
    for i in range(k):
        e = rng.uniform(1.0, 85.0)
        t = (e * 180 + rng.uniform(-300, 300)) if correlated else rng.uniform(150, 16000)
        S.append({"id": "%03d" % i, "e": e, "t": max(50.0, t)})
    return S


def main():
    out = os.path.join(ROOT, "results", "runtime")
    os.makedirs(out, exist_ok=True)
    print(f"{platform.platform()} | python {sys.version.split()[0]} | scipy {scipy.__version__} (HiGHS)")

    # ---- (A) real instances -------------------------------------------------
    rows = []
    for model in ["qwen", "claude", "gpt", "glm"]:
        S = load(model); D = {s["id"]: s for s in S}
        for prob in ["TMEB", "EMTT"]:
            mt, ht = [], []
            for beta in BETAS:
                for lvl in (BUDGETS if prob == "TMEB" else TARGETS):
                    if prob == "TMEB":
                        mt.append(med(lambda: milp_tmeb(beta, lvl, S), REPS))
                        ht.append(med(lambda: tmeb(beta, lvl, S, D), REPS))
                    else:
                        tg = lvl / 100.0 * BASE[model]
                        mt.append(med(lambda: milp_emtt(beta, tg, S), REPS))
                        ht.append(med(lambda: emtt(beta, tg, S, D), REPS))
            rows.append({"model": model, "problem": prob, "configs": len(mt),
                         "milp_ms": 1e3 * statistics.mean(mt),
                         "heur_ms": 1e3 * statistics.mean(ht),
                         "speedup": statistics.mean(mt) / statistics.mean(ht),
                         "milp_total_ms": 1e3 * sum(mt), "heur_total_ms": 1e3 * sum(ht)})
            print("  %-7s %s  MILP %.3f ms  heur %.4f ms  %.0fx"
                  % (model, prob, rows[-1]["milp_ms"], rows[-1]["heur_ms"], rows[-1]["speedup"]))
    with open(os.path.join(out, "runtime_instances.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

    # ---- (B) scaling --------------------------------------------------------
    srows = []
    for correlated in (False, True):
        for k in [11, 20, 30, 40, 60, 80, 120]:
            rng = random.Random(7)
            mt, ht, me, he = [], [], [], []
            n = 5 if k <= 60 else 3
            reps = 5 if k <= 60 else 3
            for _ in range(n):
                S = synth(k, rng, correlated); D = {s["id"]: s for s in S}
                tgt = 0.30 * sum(s["t"] for s in S)
                mt.append(med(lambda: milp_tmeb(0.61, 60.0, S), reps))
                ht.append(med(lambda: tmeb(0.61, 60.0, S, D), reps))
                me.append(med(lambda: milp_emtt(0.61, tgt, S), reps))
                he.append(med(lambda: emtt(0.61, tgt, S, D), reps))
            f_ = lambda v: 1e3 * statistics.mean(v)
            srows.append({"regime": "correlated" if correlated else "uncorrelated", "k": k,
                          "tmeb_milp_ms": f_(mt), "tmeb_heur_ms": f_(ht),
                          "emtt_milp_ms": f_(me), "emtt_heur_ms": f_(he)})
            print("  %-13s k=%-4d TMEB %8.2f / %.4f ms   EMTT %8.2f / %.4f ms"
                  % (srows[-1]["regime"], k, f_(mt), f_(ht), f_(me), f_(he)))
    with open(os.path.join(out, "runtime_scaling.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(srows[0])); w.writeheader(); w.writerows(srows)
    print("wrote results/runtime/*.csv")


if __name__ == "__main__":
    main()
