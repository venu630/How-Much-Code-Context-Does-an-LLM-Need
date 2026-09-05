#!/usr/bin/env python3
"""
TMEB (Algorithm 1: Ceiling-Sweep Greedy) and EMTT (Algorithm 2: Marginal-Cost
Greedy Covering) exactly as specified in token_optimization_final.pdf.

Inputs: the validated Claude 56-task ablation results (11 atomic categories).
No Claude execution, no new ablation, no beta fitting, no MILP.
"""
import csv, os, sys

OUT = os.path.dirname(os.path.abspath(__file__))
EPS = 1e-9

# ---------------------------------------------------------------- Stage 1
# Claude 56-task ablation, validated. e_i = 100*(1 - correct/56) pp.
# t_i = baseline_tokens - ablated_tokens (Claude token-counting API).
CLAUDE_BASELINE_TOKENS = 68472

# (id, name, correct_of_56, tokens_removed)
RAW = [
    ("01", "import_statements",                50,  1199),
    ("02", "global_declarations",              48,  4040),
    ("03", "function_class_signatures",        45,  5901),
    ("04", "conditional_headers",              37,  7472),
    ("05", "loop_headers",                     39,  3862),
    ("06", "io_statements",                    44,  2036),
    ("07", "return_control_transfer",          47,  4451),
    ("08", "assignment_expression_operations", 36, 17753),
    ("09", "comments",                         52,  8667),
    ("10", "blank_lines",                      54,   468),
    ("11", "whitespace_formatting",            53,  1100),
]

STRAT = []
for cid, name, correct, removed in RAW:
    e = 100.0 * (1.0 - correct / 56.0)
    STRAT.append({"id": cid, "name": name, "e": e, "t": float(removed),
                  "tpct": 100.0 * removed / CLAUDE_BASELINE_TOKENS})

BY_ID = {s["id"]: s for s in STRAT}
assert len(STRAT) == 11, "expected 11 categories"

BETAS   = [0.0, 0.4, 0.61, 0.8, 1.0]
BUDGETS = [5.0, 10.0, 20.0, 30.0, 60.0]      # pp
TARGETS = [2.0, 5.0, 10.0, 20.0, 30.0]       # % of baseline tokens


# ---------------------------------------------------------------- Stage 2
def E_beta(ids, beta):
    """E_beta(S) = (1-beta)*max_{i in S} e_i + beta*sum_{i in S} e_i ; E(empty)=0."""
    if not ids:
        return 0.0
    es = [BY_ID[i]["e"] for i in ids]
    return (1.0 - beta) * max(es) + beta * sum(es)


def T_of(ids):
    """T(S) = sum_{i in S} t_i (additive)."""
    return sum(BY_ID[i]["t"] for i in ids)


# ---------------------------------------------------------------- Stage 3
def tmeb(beta, budget):
    """Algorithm 1: Ceiling-Sweep Greedy for TMEB, with the 1/2-approximate
    inner pack of Remark 3 (best of {greedy fill, best single item})."""
    # beta = 0 : exact boundary rule (Remark 1 / Alg.1 line 1)
    if beta == 0.0:
        return sorted(s["id"] for s in STRAT if s["e"] <= budget + EPS)

    # strategies indexed so that e_1 <= e_2 <= ... <= e_k
    order = sorted(STRAT, key=lambda s: (s["e"], s["id"]))
    k = len(order)
    # ratio order pi: indices sorted by t_i/e_i descending
    pi = sorted(range(k), key=lambda p: (-order[p]["t"] / order[p]["e"], order[p]["id"]))

    best_S, best_T = [], 0.0
    for j in range(k):                                   # j = chosen ceiling
        ej = order[j]["e"]
        if ej > budget + EPS:                            # ceiling alone infeasible
            continue
        c0 = (budget - (1.0 - beta) * ej) / beta - ej    # additive capacity left

        # (a) greedy fill by best token-per-error ratio first
        S_fill, c = [order[j]["id"]], c0
        for p in pi:
            if p < j and order[p]["e"] <= c + EPS:
                S_fill.append(order[p]["id"])
                c -= order[p]["e"]

        # (b) Remark 3 fallback: single most token-rich admissible item that fits
        S_single, bt = [order[j]["id"]], -1.0
        for p in range(j):
            if order[p]["e"] <= c0 + EPS and order[p]["t"] > bt:
                bt, S_single = order[p]["t"], [order[j]["id"], order[p]["id"]]

        for cand in (S_fill, S_single):
            if T_of(cand) > best_T + EPS:
                best_T, best_S = T_of(cand), sorted(cand)
    return sorted(best_S)


# ---------------------------------------------------------------- Stage 4
def emtt(beta, target_tokens):
    """Algorithm 2: Marginal-Cost Greedy Covering for EMTT."""
    if T_of([s["id"] for s in STRAT]) < target_tokens - EPS:
        return None                                       # infeasible

    if beta == 0.0:
        # Remark 1 boundary rule: sort by e ascending, accumulate t until target
        S, tau = [], 0.0
        for s in sorted(STRAT, key=lambda s: (s["e"], s["id"])):
            if tau >= target_tokens - EPS:
                break
            S.append(s["id"]); tau += s["t"]
    else:
        S, tau, m = [], 0.0, 0.0
        while tau < target_tokens - EPS:
            best = None
            for s in STRAT:
                if s["id"] in S:
                    continue
                d = beta * s["e"] + (1.0 - beta) * max(0.0, s["e"] - m)
                g = min(s["t"], target_tokens - tau)
                rho = float("inf") if g <= 0 else d / g
                key = (rho, s["e"], s["id"])
                if best is None or key < best[0]:
                    best = (key, s)
            star = best[1]
            S.append(star["id"]); tau += star["t"]; m = max(m, star["e"])

    # Cleanup: drop now-redundant strategies, decreasing order of e_i
    for cid in sorted(list(S), key=lambda i: (-BY_ID[i]["e"], i)):
        trial = [x for x in S if x != cid]
        if T_of(trial) >= target_tokens - EPS and E_beta(trial, beta) < E_beta(S, beta) - EPS:
            S = trial
    return sorted(S)


# ---------------------------------------------------------------- run + write
def fmt(ids):
    return "+".join(ids) if ids else "(empty)"


def main():
    # ---- claude_strategy_inputs.csv
    with open(f"{OUT}/claude_strategy_inputs.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Category", "Name", "Error (e_i) pp", "Token reduction (t_i)",
                    "Token reduction %"])
        for s in STRAT:
            w.writerow([s["id"], s["name"], f"{s['e']:.4f}", int(s["t"]), f"{s['tpct']:.4f}"])
    print(f"[stage1] 11 categories written; baseline={CLAUDE_BASELINE_TOKENS} tokens; "
          f"sum t_i={int(T_of([s['id'] for s in STRAT]))} "
          f"({100*T_of([s['id'] for s in STRAT])/CLAUDE_BASELINE_TOKENS:.2f}%)")

    # ---- TMEB : 5 betas x 5 budgets
    tmeb_rows = []
    for b in BETAS:
        for E in BUDGETS:
            S = tmeb(b, E)
            err, tok = E_beta(S, b), T_of(S)
            tmeb_rows.append({
                "beta": b, "budget": E, "sel": fmt(S), "ids": S, "n": len(S),
                "tok": tok, "tokpct": 100.0 * tok / CLAUDE_BASELINE_TOKENS,
                "err": err, "ok": "yes" if err <= E + EPS else "NO",
            })
    with open(f"{OUT}/claude_tmeb_heuristic_results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["beta", "Error budget (pp)", "Selected categories", "Selected names",
                    "|S|", "Total token reduction", "Token reduction %",
                    "Predicted combined error (pp)", "Error budget satisfied"])
        for r in tmeb_rows:
            w.writerow([f"{r['beta']:g}", f"{r['budget']:g}", r["sel"],
                        "+".join(BY_ID[i]["name"] for i in r["ids"]) or "(empty)",
                        r["n"], int(r["tok"]), f"{r['tokpct']:.4f}",
                        f"{r['err']:.4f}", r["ok"]])

    # ---- EMTT : 5 betas x 5 targets
    emtt_rows = []
    for b in BETAS:
        for P in TARGETS:
            Tt = CLAUDE_BASELINE_TOKENS * P / 100.0
            S = emtt(b, Tt)
            if S is None:
                emtt_rows.append({"beta": b, "pct": P, "Tt": Tt, "sel": "INFEASIBLE",
                                  "ids": [], "n": 0, "tok": 0.0, "tokpct": 0.0,
                                  "err": 0.0, "ok": "NO"})
                continue
            err, tok = E_beta(S, b), T_of(S)
            emtt_rows.append({
                "beta": b, "pct": P, "Tt": Tt, "sel": fmt(S), "ids": S, "n": len(S),
                "tok": tok, "tokpct": 100.0 * tok / CLAUDE_BASELINE_TOKENS,
                "err": err, "ok": "yes" if tok >= Tt - EPS else "NO",
            })
    with open(f"{OUT}/claude_emtt_heuristic_results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["beta", "Token target %", "Token target (tokens)", "Selected categories",
                    "Selected names", "|S|", "Actual modeled token reduction",
                    "Achieved token reduction %", "Predicted combined error (pp)",
                    "Token target satisfied"])
        for r in emtt_rows:
            w.writerow([f"{r['beta']:g}", f"{r['pct']:g}", f"{r['Tt']:.2f}", r["sel"],
                        "+".join(BY_ID[i]["name"] for i in r["ids"]) or "(empty)",
                        r["n"], int(r["tok"]), f"{r['tokpct']:.4f}",
                        f"{r['err']:.4f}", r["ok"]])

    # ---- 5x5 matrices
    def matrix(path, rows, colvals, colhdr, keyfn, cellfn):
        with open(path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["beta \\ " + colhdr] + [f"{c:g}" for c in colvals])
            for b in BETAS:
                w.writerow([f"{b:g}"] + [cellfn(next(r for r in rows
                            if r["beta"] == b and keyfn(r) == c)) for c in colvals])

    matrix(f"{OUT}/claude_tmeb_selection_matrix.csv", tmeb_rows, BUDGETS,
           "budget (pp)", lambda r: r["budget"], lambda r: r["sel"])
    matrix(f"{OUT}/claude_tmeb_tokenpct_matrix.csv", tmeb_rows, BUDGETS,
           "budget (pp)", lambda r: r["budget"], lambda r: f"{r['tokpct']:.2f}")
    matrix(f"{OUT}/claude_emtt_selection_matrix.csv", emtt_rows, TARGETS,
           "target %", lambda r: r["pct"], lambda r: r["sel"])
    matrix(f"{OUT}/claude_emtt_error_matrix.csv", emtt_rows, TARGETS,
           "target %", lambda r: r["pct"], lambda r: f"{r['err']:.4f}")

    # ---------------------------------------------------------- Stage 5
    print("\n[stage5] independent re-verification from selected category IDs")
    viol = 0
    for path, kind in ((f"{OUT}/claude_tmeb_heuristic_results.csv", "TMEB"),
                       (f"{OUT}/claude_emtt_heuristic_results.csv", "EMTT")):
        with open(path) as f:
            for row in csv.DictReader(f):
                sel = row["Selected categories"]
                ids = [] if sel == "(empty)" else sel.split("+")
                b = float(row["beta"])
                e_re, t_re = E_beta(ids, b), T_of(ids)      # recomputed from IDs
                if kind == "TMEB":
                    lim = float(row["Error budget (pp)"])
                    if e_re > lim + EPS: viol += 1; print("  VIOLATION", kind, row)
                    if abs(e_re - float(row["Predicted combined error (pp)"])) > 1e-3:
                        viol += 1; print("  MISMATCH err", kind, row)
                else:
                    need = float(row["Token target (tokens)"])
                    if t_re < need - EPS: viol += 1; print("  VIOLATION", kind, row)
                    if abs(t_re - float(row["Actual modeled token reduction"])) > 1e-3:
                        viol += 1; print("  MISMATCH tok", kind, row)
    print(f"[stage5] rows checked: TMEB={len(tmeb_rows)} EMTT={len(emtt_rows)}; violations={viol}")

    # ---------------------------------------------------------- Stage 9
    print(f"""
Claude strategies                       = {len(STRAT)}
Beta values                           = {len(BETAS)}
TMEB budgets                          = {len(BUDGETS)}
TMEB heuristic instances              = {len(tmeb_rows)}
EMTT targets                          = {len(TARGETS)}
EMTT heuristic instances              = {len(emtt_rows)}
Total heuristic optimization runs     = {len(tmeb_rows)+len(emtt_rows)}
Claude generations performed            = 0
New ablation experiments performed    = 0""")
    return 1 if viol else 0


if __name__ == "__main__":
    sys.exit(main())
