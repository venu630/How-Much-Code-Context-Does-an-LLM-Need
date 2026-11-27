#!/usr/bin/env python3
import csv, json, collections, statistics as st
S = "server"; FAMS = ["qwen", "claude", "gpt", "glm"]
LAB = {"qwen": "Qwen3-Coder-Next", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini", "glm": "GLM-4.5-Air"}
COL = {"qwen": "cQwen", "claude": "cClaude", "gpt": "cGPT", "glm": "cGLM"}
sel = json.load(open(f"{S}/budget_selection/selected_budgets.json"))
names = sel["tier_names"]; B = sel["budgets_pp"]; T = sel["targets_pct"]
TN = {"q0.2": "low (20\\%)", "knee": "knee", "q0.5": "medium (50\\%)", "q0.75": "high (75\\%)"}
fr = collections.defaultdict(list)
for r in csv.DictReader(open(f"{S}/frontier/pareto_frontiers.csv")):
    fr[(r["model_family"], r["beta"])].append((float(r["predicted_error_pp"]), float(r["reduction_pct"]), r["subset"]))
def setfmt(s): return "---" if s in ("(empty)", "") else "+\\allowbreak{}".join(str(int(x)) for x in s.split("+"))
L = []
# (a) frontier summary: points (all / E<=100), R_m and knee at each beta>=0.4
L.append(r"""\begin{table}[htbp]
\centering
\caption{Predicted Pareto frontiers of the $2^{11}$ category subsets per model and $\beta$. Points: nondominated subsets in total and within the meaningful range $E_\beta\le100$~pp; $R_m$: largest reduction attainable within that range; knee: the frontier point within that range farthest from the chord joining its end points, with its predicted error, reduction and categories (numbers as in Table~\ref{tab:heur95-inputs}). Every frontier point was verified by the MILP in both directions (1,134 points, 2,268 solves).}
\label{tab:front95-summary}
\scriptsize
\setlength{\tabcolsep}{3pt}
\begin{tabular}{l r rr r rr >{\raggedright\arraybackslash}p{3.1cm}}
\toprule
Model & $\beta$ & Points & $\le100$~pp & $R_m$ (\%) & Knee $E$ (pp) & Knee $T$ (\%) & Knee categories \\
\midrule""")
for f in FAMS:
    for b in ["0", "0.4", "0.6", "0.8", "1"]:
        pts = fr[(f, b)]; tr = [p for p in pts if p[0] <= 100]
        E0, E1 = tr[0][0], tr[-1][0]; T0, T1 = tr[0][1], tr[-1][1]
        kn = max(tr, key=lambda p: (p[1] - T0) / (T1 - T0) - (p[0] - E0) / (E1 - E0))
        lab = f"\\cellcolor{{{COL[f]}}}{LAB[f]}" if b == "0" else ""
        L.append(f"{lab} & {b} & {len(pts)} & {len(tr)} & {tr[-1][1]:.2f} & {kn[0]:.2f} & {kn[1]:.2f} & {setfmt(kn[2])} \\\\")
    if f != "glm": L.append(r"\midrule")
L.append(r"\bottomrule" + "\n" + r"\end{tabular}" + "\n" + r"\end{table}" + "\n")
# (b) tier table at reference beta
tiers = sel["rule"]["0.6"]["tiers"]
L.append(r"""\begin{table}[htbp]
\centering
\caption{Tier points on the $\beta=0.6$ frontiers (within $E_\beta\le100$~pp) and the common budgets they define. For each model and tier: the smallest frontier error at which the reduction reaches the stated fraction of $R_m$ (or the knee), with the reduction at that point. The common budget is the median over the four models rounded up to the next integer; the common target is the median over the models of the optimal reduction at that budget, rounded up.}
\label{tab:front95-tiers}
\footnotesize
\setlength{\tabcolsep}{3.5pt}
\begin{tabular}{l """ + " ".join(f">{{\\columncolor{{{COL[f]}}}}}r>{{\\columncolor{{{COL[f]}}}}}r" for f in FAMS) + r""" r r r}
\toprule
 & """ + " & ".join(f"\\multicolumn{{2}}{{>{{\\columncolor{{{COL[f]}}}}}c}}{{{LAB[f]}}}" for f in FAMS) + r""" & Median & Budget & Target \\
\cmidrule(lr){2-3}\cmidrule(lr){4-5}\cmidrule(lr){6-7}\cmidrule(lr){8-9}
Tier & $E$ & $T$ & $E$ & $T$ & $E$ & $T$ & $E$ & $T$ & $E$ (pp) & $E$ (pp) & $T$ (\%) \\
\midrule""")
for n, Bk, Tk in zip(names, B, T):
    med = st.median([tiers[n][k][0] for k in range(4)])
    L.append(f"{TN[n]} & " + " & ".join(f"{tiers[n][k][0]:.2f} & {tiers[n][k][1]:.2f}" for k in range(4)) + f" & {med:.2f} & {Bk} & {Tk} \\\\")
L.append(r"\bottomrule" + "\n" + r"\end{tabular}" + "\n" + r"\end{table}" + "\n")
# (c) sensitivity
L.append(r"""\begin{table}[htbp]
\centering
\caption{The same rule applied to the frontiers of the other mixing parameters. Budgets in percentage points, targets in percent of the baseline; the $\beta=0.6$ row is the adopted grid.}
\label{tab:front95-sensitivity}
\small
\begin{tabular}{l rrrr rrrr}
\toprule
 & \multicolumn{4}{c}{Error budgets $E$ (pp)} & \multicolumn{4}{c}{Token targets $T_{\text{target}}$ (\%)} \\
\cmidrule(lr){2-5}\cmidrule(lr){6-9}
$\beta$ & low & knee & medium & high & low & knee & medium & high \\
\midrule""")
for r in csv.DictReader(open(f"{S}/budget_selection/sensitivity_other_betas.csv")):
    L.append(f"{r['beta']} & " + " & ".join(r[f"budget_{n}"] for n in names) + " & " + " & ".join(r[f"target_{n}"] for n in names) + r" \\")
L.append(r"\bottomrule" + "\n" + r"\end{tabular}" + "\n" + r"\end{table}" + "\n")
# (d) solutions at the selected grid, beta=0.6
sol = collections.defaultdict(dict)
for r in csv.DictReader(open(f"{S}/budget_selection/solutions_at_selected_budgets.csv")):
    if r["beta"] == "0.6": sol[(r["model_family"], r["problem"])][r["tier"]] = r
L.append(r"""\begin{table}[htbp]
\centering
\caption{Exact solutions at the selected grid under $\beta=0.6$: for every model, the optimal set, its reduction (\%) and predicted error (pp) at each common error budget (TMEB) and each common token target (EMTT). All 32 solutions are non-empty and feasible and the four solutions of every model and problem are pairwise distinct.}
\label{tab:front95-solutions}
\scriptsize
\setlength{\tabcolsep}{3pt}
\begin{tabular}{l r >{\raggedright\arraybackslash}p{2.9cm} r r r >{\raggedright\arraybackslash}p{2.9cm} r r}
\toprule
 & \multicolumn{4}{c}{TMEB at budget $E$} & \multicolumn{4}{c}{EMTT at target $T_{\text{target}}$} \\
\cmidrule(lr){2-5}\cmidrule(lr){6-9}
Tier & $E$ & Set & $T$ & $E_\beta$ & $T_{\text{target}}$ & Set & $T$ & $E_\beta$ \\
\midrule""")
for f in FAMS:
    L.append(f"\\multicolumn{{9}}{{l}}{{\\cellcolor{{{COL[f]}}}\\textit{{{LAB[f]}}}}} \\\\")
    for n in names:
        a = sol[(f, "TMEB")][n]; b_ = sol[(f, "EMTT")][n]
        eb = b_["predicted_error_pp"]; eb = f"\\textbf{{{eb}}}" if float(eb) > 100 else eb
        L.append(f"{TN[n]} & {a['level']} & {setfmt(a['optimal_set'])} & {a['reduction_pct']} & {a['predicted_error_pp']} & {b_['level']} & {setfmt(b_['optimal_set'])} & {b_['reduction_pct']} & {eb} \\\\")
    if f != "glm": L.append(r"\midrule")
L.append(r"\bottomrule" + "\n" + r"\end{tabular}" + "\n" + r"\end{table}" + "\n")
parts = "\n".join(L).split("\\begin{table}[htbp]")
for nm, p in zip(["tab_front95_summary", "tab_front95_tiers", "tab_front95_sensitivity", "tab_front95_solutions"], [x for x in parts if x.strip()]):
    open(f"../files/{nm}.tex", "w").write("\\begin{table}[htbp]" + p)
print("tables written")
