#!/usr/bin/env python3
"""Tables for the per-model budget-selection section (tab_frontpm_*.tex) from server/{inputs,frontier,budget_selection}."""
import csv, json, collections, statistics as st
S = "server"; FAMS = ["qwen", "claude", "gpt", "glm"]; OUT = "../files"
LAB = {"qwen": "Qwen3-Coder-Next", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini", "glm": "GLM-4.5-Air"}
COL = {"qwen": "cQwen", "claude": "cClaude", "gpt": "cGPT", "glm": "cGLM"}
INST = json.load(open(f"{S}/inputs/instance_data.json"))
sel = json.load(open(f"{S}/budget_selection/selected_budgets.json"))
names = sel["tier_names"]; names_all = sel["tier_names_all"]; B = sel["budgets_pp"]; T = sel["targets_pct"]
TN = {"q0.2": "low (20\\%)", "knee": "knee", "q0.5": "medium (50\\%)", "q0.75": "high (75\\%)"}
fr = collections.defaultdict(list)
for r in csv.DictReader(open(f"{S}/frontier/pareto_frontiers.csv")):
    fr[(r["model_family"], r["beta"])].append((float(r["predicted_error_pp"]), float(r["reduction_pct"]), r["subset"]))
def setfmt(s): return "---" if s in ("(empty)", "") else "+\\allowbreak{}".join(str(int(x)) for x in s.split("+"))
def table(name, body): open(f"{OUT}/{name}.tex", "w").write(body)
# (0) inputs
L = [r"\begin{table}[htbp]", r"\centering",
     r"\caption{Instance data of the per-model solved sets (run~1 of Section~\ref{sec:ablation-per-model}): single-category error $e_i$ in percentage points of the model's $N$ problems and token reduction $t_i$ as a percentage of the model's visible baseline tokens (aggregate over the $N$ programs, each model's own tokenizer). Category numbers as in Table~\ref{tab:ablation95-error-vs-tokens}.}",
     r"\label{tab:frontpm-inputs}", r"\footnotesize", r"\setlength{\tabcolsep}{4pt}", r"\renewcommand{\arraystretch}{1.08}",
     r"\begin{tabular}{r l " + " ".join(f">{{\\columncolor{{{COL[f]}}}}}r>{{\\columncolor{{{COL[f]}}}}}r" for f in FAMS) + "}", r"\toprule",
     r" & & " + " & ".join(f"\\multicolumn{{2}}{{>{{\\columncolor{{{COL[f]}}}}}c}}{{{LAB[f]} ($N={INST[f]['n_tasks']}$)}}" for f in FAMS) + r" \\",
     r"\cmidrule(lr){3-4}\cmidrule(lr){5-6}\cmidrule(lr){7-8}\cmidrule(lr){9-10}",
     r"\# & Category & " + " & ".join(r"$e_i$ & $t_i$ (\%)" for _ in FAMS) + r" \\", r"\midrule"]
NAMES = {}
for k, c in enumerate(INST["qwen"]["categories"]): NAMES[c["id"]] = c["name"].replace("_", " ")
for k in range(11):
    cid = INST["qwen"]["categories"][k]["id"]
    L.append(f"{int(cid)} & {NAMES[cid]} & " + " & ".join(f"{INST[f]['categories'][k]['e']:.2f} & {INST[f]['categories'][k]['tpct']:.2f}" for f in FAMS) + r" \\")
L.append(r"\midrule"); L.append(r" & Baseline tokens & " + " & ".join(f"\\multicolumn{{2}}{{r}}{{{INST[f]['baseline_tokens']:,}}}" for f in FAMS) + r" \\")
L += [r"\bottomrule", r"\end{tabular}", r"\end{table}", ""]; table("tab_frontpm_inputs", "\n".join(L))
# (a) frontier summary
npts = sum(len(fr[(f, b)]) for f in FAMS for b in ["0", "0.4", "0.6", "0.8", "1"])
L = [r"\begin{table}[htbp]", r"\centering",
     r"\caption{Predicted Pareto frontiers of the $2^{11}$ category subsets per model and $\beta$ on the per-model solved sets. Points: nondominated subsets in total and within the meaningful range $E_\beta\le100$~pp; $R_m$: largest reduction attainable within that range; knee: the frontier point within that range farthest from the chord joining its end points. Every frontier point was verified by the MILP in both directions (%d points, %d solves).}" % (npts, 2 * npts),
     r"\label{tab:frontpm-summary}", r"\scriptsize", r"\setlength{\tabcolsep}{3pt}",
     r"\begin{tabular}{l r rr r rr >{\raggedright\arraybackslash}p{3.1cm}}", r"\toprule",
     r"Model & $\beta$ & Points & $\le100$~pp & $R_m$ (\%) & Knee $E$ (pp) & Knee $T$ (\%) & Knee categories \\", r"\midrule"]
for f in FAMS:
    for b in ["0", "0.4", "0.6", "0.8", "1"]:
        pts = fr[(f, b)]; tr = [p for p in pts if p[0] <= 100]
        E0, E1 = tr[0][0], tr[-1][0]; T0, T1 = tr[0][1], tr[-1][1]
        kn = max(tr, key=lambda p: (p[1] - T0) / (T1 - T0) - (p[0] - E0) / (E1 - E0))
        lab = f"\\cellcolor{{{COL[f]}}}{LAB[f]}" if b == "0" else ""
        L.append(f"{lab} & {b} & {len(pts)} & {len(tr)} & {tr[-1][1]:.2f} & {kn[0]:.2f} & {kn[1]:.2f} & {setfmt(kn[2])} \\\\")
    if f != "glm": L.append(r"\midrule")
L += [r"\bottomrule", r"\end{tabular}", r"\end{table}", ""]; table("tab_frontpm_summary", "\n".join(L))
# (b) tiers at reference beta (all four tiers; dropped one marked)
tiers = sel["rule"][sel["reference_beta"]]["tiers"]
L = [r"\begin{table}[htbp]", r"\centering",
     r"\caption{Tier points on the $\beta=0.6$ frontiers of the per-model solved sets (within $E_\beta\le100$~pp) and the common budgets they define. For each model and tier: the smallest frontier error at which the reduction reaches the stated fraction of $R_m$ (or the knee), with the reduction at that point. The common budget is the median over the four models rounded up; the common target is the median of the optimal reduction at that budget, rounded up. The knee tier coincides with the low tier (same target) and is dropped.}",
     r"\label{tab:frontpm-tiers}", r"\footnotesize", r"\setlength{\tabcolsep}{3.5pt}",
     r"\begin{tabular}{l " + " ".join(f">{{\\columncolor{{{COL[f]}}}}}r>{{\\columncolor{{{COL[f]}}}}}r" for f in FAMS) + " r r r}", r"\toprule",
     r" & " + " & ".join(f"\\multicolumn{{2}}{{>{{\\columncolor{{{COL[f]}}}}}c}}{{{LAB[f]}}}" for f in FAMS) + r" & Median & Budget & Target \\",
     r"\cmidrule(lr){2-3}\cmidrule(lr){4-5}\cmidrule(lr){6-7}\cmidrule(lr){8-9}",
     r"Tier & $E$ & $T$ & $E$ & $T$ & $E$ & $T$ & $E$ & $T$ & $E$ (pp) & $E$ (pp) & $T$ (\%) \\", r"\midrule"]
rule = sel["rule"][sel["reference_beta"]]
for n in names_all:
    med = st.median([tiers[n][k][0] for k in range(4)]); drop = n in sel["dropped_tiers"]
    L.append(f"{TN[n]}{' (dropped)' if drop else ''} & " + " & ".join(f"{tiers[n][k][0]:.2f} & {tiers[n][k][1]:.2f}" for k in range(4)) + f" & {med:.2f} & {'(' if drop else ''}{rule['budgets'][n]}{')' if drop else ''} & {'(' if drop else ''}{rule['targets'][n]}{')' if drop else ''} \\\\")
L += [r"\bottomrule", r"\end{tabular}", r"\end{table}", ""]; table("tab_frontpm_tiers", "\n".join(L))
# (c) sensitivity
L = [r"\begin{table}[htbp]", r"\centering",
     r"\caption{The rule applied to the frontiers of the other mixing parameters on the per-model solved sets. Budgets in percentage points, targets in percent of the baseline; the $\beta=0.6$ row is the adopted grid (knee tier dropped).}",
     r"\label{tab:frontpm-sensitivity}", r"\small", r"\begin{tabular}{l rrrr rrrr}", r"\toprule",
     r" & \multicolumn{4}{c}{Error budgets $E$ (pp)} & \multicolumn{4}{c}{Token targets $T_{\text{target}}$ (\%)} \\", r"\cmidrule(lr){2-5}\cmidrule(lr){6-9}",
     r"$\beta$ & low & knee & medium & high & low & knee & medium & high \\", r"\midrule"]
for r in csv.DictReader(open(f"{S}/budget_selection/sensitivity_other_betas.csv")):
    L.append(f"{r['beta']} & " + " & ".join(r[f"budget_{n}"] for n in names_all) + " & " + " & ".join(r[f"target_{n}"] for n in names_all) + r" \\")
L += [r"\bottomrule", r"\end{tabular}", r"\end{table}", ""]; table("tab_frontpm_sensitivity", "\n".join(L))
# (d) solutions at beta=0.6
sol = collections.defaultdict(dict)
for r in csv.DictReader(open(f"{S}/budget_selection/solutions_at_selected_budgets.csv")):
    if r["beta"] == "0.6": sol[(r["model_family"], r["problem"])][r["tier"]] = r
L = [r"\begin{table}[htbp]", r"\centering",
     r"\caption{Exact solutions at the selected grid of the per-model solved sets under $\beta=0.6$: for every model, the optimal set, its reduction (\%) and predicted error (pp) at each common error budget (TMEB) and each common token target (EMTT). All 24 solutions are non-empty and feasible and the three solutions of every model and problem are pairwise distinct; predicted errors above 100~pp are in bold.}",
     r"\label{tab:frontpm-solutions}", r"\scriptsize", r"\setlength{\tabcolsep}{3pt}",
     r"\begin{tabular}{l r >{\raggedright\arraybackslash}p{2.9cm} r r r >{\raggedright\arraybackslash}p{2.9cm} r r}", r"\toprule",
     r" & \multicolumn{4}{c}{TMEB at budget $E$} & \multicolumn{4}{c}{EMTT at target $T_{\text{target}}$} \\", r"\cmidrule(lr){2-5}\cmidrule(lr){6-9}",
     r"Tier & $E$ & Set & $T$ & $E_\beta$ & $T_{\text{target}}$ & Set & $T$ & $E_\beta$ \\", r"\midrule"]
for f in FAMS:
    L.append(f"\\multicolumn{{9}}{{l}}{{\\cellcolor{{{COL[f]}}}\\textit{{{LAB[f]}}}}} \\\\")
    for n in names:
        a = sol[(f, "TMEB")][n]; b_ = sol[(f, "EMTT")][n]
        eb = b_["predicted_error_pp"]; eb = f"\\textbf{{{eb}}}" if float(eb) > 100 else eb
        L.append(f"{TN[n]} & {a['level']} & {setfmt(a['optimal_set'])} & {a['reduction_pct']} & {a['predicted_error_pp']} & {b_['level']} & {setfmt(b_['optimal_set'])} & {b_['reduction_pct']} & {eb} \\\\")
    if f != "glm": L.append(r"\midrule")
L += [r"\bottomrule", r"\end{tabular}", r"\end{table}", ""]; table("tab_frontpm_solutions", "\n".join(L))
print("tables written; grid", B, T)
