#!/usr/bin/env python3
# PORTED 2026-11-21 from heuristics_bench95_v1/scripts/run_heuristics_bench95.py onto the per-model solved sets (N per model); changes: ROOT and the N in e_i.
"""Stage 2: TMEB by Ceiling-Sweep Greedy (Algorithm 1) and EMTT by EMTT_2 (Marginal-Cost Greedy
Covering + cleanup + swap pass) on the common-95 instance data. Ported from
heuristics_per_model_v1/scripts/run_heuristics_permodel.py (TMEB, EMTT loop, cleanup unchanged);
the swap pass follows Algorithm EMTT_2 of the earlier draft. No model execution, no MILP here."""
import csv, json, os, sys
C = "<SERVER_ROOT>"
ROOT = C + "/heuristics_permodel_bench_v1"
INST = json.load(open(ROOT + "/inputs/instance_data.json"))
EPS = 1e-9
BETAS = [0.0, 0.4, 0.6, 0.8, 1.0]
BUDGETS = [5.0, 7.0, 16.0, 48.0, 80.0]   # pp (per-model grid: 3 frontier tiers + 5, 7 sensitivity)
TARGETS = [5.0, 7.0, 13.0, 27.0, 42.0]    # % of baseline tokens (per-model grid)

class Instance:
    def __init__(self, fam):
        d = INST[fam]
        self.fam = fam; self.base = d["baseline_tokens"]
        self.STRAT = [{"id": s["id"], "name": s["name"], "e": float(s["e"]), "t": float(s["t"]), "tpct": s["tpct"]} for s in d["categories"]]
        self.BY = {s["id"]: s for s in self.STRAT}
    def E(self, ids, beta):
        if not ids: return 0.0
        es = [self.BY[i]["e"] for i in ids]
        return (1.0 - beta) * max(es) + beta * sum(es)
    def T(self, ids):
        return sum(self.BY[i]["t"] for i in ids)

    def tmeb(self, beta, budget):
        S_ = self.STRAT
        if beta == 0.0:
            return sorted(s["id"] for s in S_ if s["e"] <= budget + EPS)
        order = sorted(S_, key=lambda s: (s["e"], s["id"])); k = len(order)
        pi = sorted(range(k), key=lambda p: (-(order[p]["t"] / order[p]["e"]) if order[p]["e"] > 0 else float("-inf"), order[p]["id"]))
        best_S, best_T = [], 0.0
        for j in range(k):
            ej = order[j]["e"]
            if ej > budget + EPS: continue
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
                if self.T(cand) > best_T + EPS:
                    best_T, best_S = self.T(cand), sorted(cand)
        return sorted(best_S)

    def cleanup(self, S, beta, Tt):
        S = list(S)
        for cid in sorted(list(S), key=lambda i: (-self.BY[i]["e"], i)):
            trial = [x for x in S if x != cid]
            if self.T(trial) >= Tt - EPS and self.E(trial, beta) < self.E(S, beta) - EPS:
                S = trial
        return sorted(S)

    def emtt_greedy(self, beta, Tt):
        """Lines 1-22: Marginal-Cost Greedy Covering with delete-only cleanup."""
        if self.T([s["id"] for s in self.STRAT]) < Tt - EPS: return None
        if beta == 0.0:
            S, tau = [], 0.0
            for s in sorted(self.STRAT, key=lambda s: (s["e"], s["id"])):
                if tau >= Tt - EPS: break
                S.append(s["id"]); tau += s["t"]
        else:
            S, tau, m = [], 0.0, 0.0
            while tau < Tt - EPS:
                best = None
                for s in self.STRAT:
                    if s["id"] in S: continue
                    d = beta * s["e"] + (1.0 - beta) * max(0.0, s["e"] - m)
                    g = min(s["t"], Tt - tau)
                    rho = float("inf") if g <= 0 else d / g
                    key = (rho, s["e"], s["id"])
                    if best is None or key < best[0]: best = (key, s)
                star = best[1]; S.append(star["id"]); tau += star["t"]; m = max(m, star["e"])
        return self.cleanup(S, beta, Tt)

    def emtt2(self, beta, Tt):
        """EMTT_2 = greedy + cleanup, then the swap pass (lines 23-33)."""
        S = self.emtt_greedy(beta, Tt)
        if S is None: return None
        ids = [s["id"] for s in self.STRAT]
        while True:
            best, bestE = S, self.E(S, beta)
            for i in S:
                for j in ids:
                    if j in S: continue
                    Sp = self.cleanup(sorted([x for x in S if x != i] + [j]), beta, Tt)
                    if self.T(Sp) >= Tt - EPS and self.E(Sp, beta) < bestE - EPS:
                        best, bestE = Sp, self.E(Sp, beta)
            if best == S: break
            S = best
        return sorted(S)

def fmt(ids): return "+".join(ids) if ids else "(empty)"

def run(fam):
    I = Instance(fam); OUT = ROOT + "/results"; os.makedirs(OUT, exist_ok=True)
    names = lambda ids: "+".join(I.BY[i]["name"] for i in ids) or "(empty)"
    tm = []
    for b in BETAS:
        for E in BUDGETS:
            S = I.tmeb(b, E); err, tok = I.E(S, b), I.T(S)
            tm.append({"beta": b, "budget": E, "ids": S, "tok": tok, "tokpct": 100 * tok / I.base, "err": err, "ok": err <= E + EPS})
    with open(f"{OUT}/{fam}_tmeb_heuristic_results.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["beta", "Error budget (pp)", "Selected categories", "Selected names", "|S|", "Total token reduction", "Token reduction %", "Predicted combined error (pp)", "Error budget satisfied"])
        for r in tm: w.writerow([f"{r['beta']:g}", f"{r['budget']:g}", fmt(r["ids"]), names(r["ids"]), len(r["ids"]), int(r["tok"]), f"{r['tokpct']:.4f}", f"{r['err']:.4f}", "yes" if r["ok"] else "NO"])
    em = []
    for b in BETAS:
        for P in TARGETS:
            Tt = I.base * P / 100.0
            S0 = I.emtt_greedy(b, Tt); S = I.emtt2(b, Tt)
            assert S is not None
            err, tok = I.E(S, b), I.T(S)
            em.append({"beta": b, "pct": P, "Tt": Tt, "ids": S, "ids_delete_only": S0, "err_delete_only": I.E(S0, b), "tok": tok, "tokpct": 100 * tok / I.base, "err": err, "ok": tok >= Tt - EPS})
    with open(f"{OUT}/{fam}_emtt_heuristic_results.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["beta", "Token target %", "Token target (tokens)", "Selected categories", "Selected names", "|S|", "Actual modeled token reduction", "Achieved token reduction %", "Predicted combined error (pp)", "Token target satisfied", "Delete-only selection", "Delete-only error (pp)", "Swap pass changed"])
        for r in em: w.writerow([f"{r['beta']:g}", f"{r['pct']:g}", f"{r['Tt']:.2f}", fmt(r["ids"]), names(r["ids"]), len(r["ids"]), int(r["tok"]), f"{r['tokpct']:.4f}", f"{r['err']:.4f}", "yes" if r["ok"] else "NO", fmt(r["ids_delete_only"]), f"{r['err_delete_only']:.4f}", "yes" if r["ids"] != r["ids_delete_only"] else "no"])
    def matrix(path, rows, cols, hdr, key, cell):
        with open(path, "w", newline="") as f:
            w = csv.writer(f); w.writerow(["beta \\ " + hdr] + [f"{c:g}" for c in cols])
            for b in BETAS: w.writerow([f"{b:g}"] + [cell(next(r for r in rows if r["beta"] == b and key(r) == c)) for c in cols])
    matrix(f"{OUT}/{fam}_tmeb_selection_matrix.csv", tm, BUDGETS, "budget (pp)", lambda r: r["budget"], lambda r: fmt(r["ids"]))
    matrix(f"{OUT}/{fam}_tmeb_tokenpct_matrix.csv", tm, BUDGETS, "budget (pp)", lambda r: r["budget"], lambda r: f"{r['tokpct']:.2f}")
    matrix(f"{OUT}/{fam}_tmeb_error_matrix.csv", tm, BUDGETS, "budget (pp)", lambda r: r["budget"], lambda r: f"{r['err']:.2f}")
    matrix(f"{OUT}/{fam}_emtt_selection_matrix.csv", em, TARGETS, "target %", lambda r: r["pct"], lambda r: fmt(r["ids"]))
    matrix(f"{OUT}/{fam}_emtt_error_matrix.csv", em, TARGETS, "target %", lambda r: r["pct"], lambda r: f"{r['err']:.2f}")
    matrix(f"{OUT}/{fam}_emtt_tokenpct_matrix.csv", em, TARGETS, "target %", lambda r: r["pct"], lambda r: f"{r['tokpct']:.2f}")
    # re-verification from IDs
    viol = 0
    for r in tm:
        if I.E(r["ids"], r["beta"]) > r["budget"] + EPS: viol += 1
    for r in em:
        if I.T(r["ids"]) < r["Tt"] - EPS: viol += 1
    swaps = sum(1 for r in em if r["ids"] != r["ids_delete_only"])
    print(f"[heur] {fam}: TMEB {len(tm)} runs, EMTT_2 {len(em)} runs, violations={viol}, swap pass changed {swaps} EMTT selections, TMEB empty selections={sum(1 for r in tm if not r['ids'])}")
    return viol

if __name__ == "__main__":
    v = sum(run(f) for f in ["qwen", "claude", "gpt", "glm"])
    print("[heur] model calls: 0 | ablations executed: 0 | total heuristic runs:", 4 * 2 * len(BETAS) * len(BUDGETS), "| violations:", v)
    sys.exit(1 if v else 0)
