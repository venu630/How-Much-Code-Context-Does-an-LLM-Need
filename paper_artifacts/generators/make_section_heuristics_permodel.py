#!/usr/bin/env python3
"""Generate files/section_heuristics_bench95.tex (tables) from the pulled server CSVs."""
import csv, json
S = "server"; OUTDIR = "../files"
FAMS = ["qwen", "claude", "gpt", "glm"]
LAB = {"qwen": "Qwen3-Coder-Next", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini", "glm": "GLM-4.5-Air"}
COL = {"qwen": "cQwen", "claude": "cClaude", "gpt": "cGPT", "glm": "cGLM"}
CAT = ["Import statements", "Global declarations", "Function/class signatures", "Conditional headers", "Loop headers", "I/O statements", "Return/control transfer", "Assignment/expression", "Comments", "Blank lines", "Whitespace formatting"]
inst = json.load(open(f"{S}/inputs/instance_data.json"))
def mat(fam, kind, what):
    rows = list(csv.reader(open(f"{S}/results/{fam}_{kind}_{what}_matrix.csv")))
    return rows[0][1:], {r[0]: r[1:] for r in rows[1:]}
def setfmt(s):
    if s == "(empty)": return "---"
    return "+\\allowbreak{}".join(str(int(x)) for x in s.split("+"))
L = []
# ---- inputs table
L.append(r"""\begin{table}[htbp]
\centering
\caption{Instance data for strategy selection on the per-model solved sets: the single-category error $e_i$ in percentage points of the model's $N$ problems (run~1 of Section~\ref{sec:ablation-per-model}, Table~\ref{tab:ablation-per-model-588}) and the aggregate token reduction $t_i$ as a percentage of the model's $N$-program visible baseline, counted with that model's own tokenizer or counting endpoint. Category numbers are used in Tables~\ref{tab:heurpm-tmeb-sets} and~\ref{tab:heurpm-emtt-sets}.}
\label{tab:heurpm-inputs}
\footnotesize
\setlength{\tabcolsep}{4pt}
\renewcommand{\arraystretch}{1.1}
\begin{tabular}{r l """ + " ".join(f">{{\\columncolor{{{COL[f]}}}}}r>{{\\columncolor{{{COL[f]}}}}}r" for f in FAMS) + r"""}
\toprule
 & & """ + " & ".join(f"\\multicolumn{{2}}{{>{{\\columncolor{{{COL[f]}}}}}c}}{{{LAB[f]} ($N={inst[f]['n_tasks']}$)}}" for f in FAMS) + r""" \\
\cmidrule(lr){3-4}\cmidrule(lr){5-6}\cmidrule(lr){7-8}\cmidrule(lr){9-10}
\# & Category & $e_i$ & $t_i$ (\%) & $e_i$ & $t_i$ (\%) & $e_i$ & $t_i$ (\%) & $e_i$ & $t_i$ (\%) \\
\midrule""")
for k in range(11):
    L.append(f"{k+1} & {CAT[k]} & " + " & ".join(f"{inst[f]['categories'][k]['e']:.2f} & {inst[f]['categories'][k]['tpct']:.2f}" for f in FAMS) + r" \\")
L.append(r"\midrule")
L.append(" & Sum of $t_i$ & " + " & ".join(f"-- & {sum(c['tpct'] for c in inst[f]['categories']):.2f}" for f in FAMS) + r" \\")
L.append(" & Baseline tokens & " + " & ".join(f"\\multicolumn{{2}}{{>{{\\columncolor{{{COL[f]}}}}}r}}{{{inst[f]['baseline_tokens']:,}}}" for f in FAMS) + r" \\")
L.append(r"\bottomrule" + "\n" + r"\end{tabular}" + "\n" + r"\end{table}" + "\n")
# ---- 2x2 matrices
def block_table(kind, what, label, caption, colhdr):
    cols, _ = mat("qwen", kind, what)
    L.append(r"\begin{table}[htbp]" + "\n" + r"\centering" + "\n" + f"\\caption{{{caption}}}" + "\n" + f"\\label{{{label}}}" + "\n" + r"\small" + "\n" + r"\setlength{\tabcolsep}{5pt}" + "\n" + r"\renewcommand{\arraystretch}{1.1}")
    L.append("\\begin{tabular}{l " + "r"*len(cols) + " @{\\hspace{14pt}} l " + "r"*len(cols) + "}\n\\toprule")
    for pair in (("qwen", "claude"), ("gpt", "glm")):
        L.append(" & " + " & & ".join(f"\\multicolumn{{{len(cols)}}}{{>{{\\columncolor{{{COL[f]}}}}}c}}{{{LAB[f]}}}" for f in pair) + r" \\")
        L.append(f"\\cmidrule(lr){{2-{1+len(cols)}}}\\cmidrule(lr){{{3+len(cols)}-{2+2*len(cols)}}}")
        L.append(" & ".join([f"$\\beta$ {colhdr}"] + cols + [f"$\\beta$ {colhdr}"] + cols) + r" \\" + "\n" + r"\midrule")
        ms = [mat(f, kind, what)[1] for f in pair]
        for b in ["0", "0.4", "0.6", "0.8", "1"]:
            L.append(" & ".join([b] + [f"\\cellcolor{{{COL[pair[0]]}}}{v}" for v in ms[0][b]] + [b] + [f"\\cellcolor{{{COL[pair[1]]}}}{v}" for v in ms[1][b]]) + r" \\")
        L.append(r"\bottomrule" if pair[0] == "gpt" else r"\midrule\midrule")
    L.append(r"\end{tabular}" + "\n" + r"\end{table}" + "\n")
def sets_table(kind, label, caption, unit):
    cols, _ = mat("qwen", kind, "selection")
    L.append(r"\begin{table}[htbp]" + "\n" + r"\centering" + "\n" + f"\\caption{{{caption}}}" + "\n" + f"\\label{{{label}}}" + "\n" + r"\scriptsize" + "\n" + r"\setlength{\tabcolsep}{3pt}")
    L.append("\\begin{tabular}{l *{" + str(len(cols)) + "}{>{\\raggedright\\arraybackslash}p{2.2cm}}}\n\\toprule")
    L.append(" & ".join(["$\\beta$"] + [f"{c}{unit}" for c in cols]) + r" \\" + "\n" + r"\midrule")
    for i, f in enumerate(FAMS):
        if i: L.append(r"\midrule")
        L.append(f"\\multicolumn{{{1+len(cols)}}}{{l}}{{\\cellcolor{{{COL[f]}}}\\textit{{{LAB[f]}}}}} \\\\")
        m = mat(f, kind, "selection")[1]
        for b in ["0", "0.4", "0.6", "0.8", "1"]:
            L.append(" & ".join([b] + [setfmt(v) for v in m[b]]) + r" \\")
    L.append(r"\bottomrule" + "\n" + r"\end{tabular}" + "\n" + r"\end{table}" + "\n")
block_table("tmeb", "tokenpct", "tab:heurpm-tmeb", r"Achieved token reduction (\% of that model's visible baseline) for TMEB under Ceiling-Sweep Greedy on the per-model inputs. Rows are the mixing parameter $\beta$, columns the error budget $E$ in percentage points. Every run satisfies its budget; $\beta=0$ and $\beta=1$ bracket every intermediate row.", r"$\backslash$ $E$")
sets_table("tmeb", "tab:heurpm-tmeb-sets", r"Categories selected by Ceiling-Sweep Greedy for TMEB (numbers as in Table~\ref{tab:heurpm-inputs}). Columns are error budgets in percentage points.", " pp")
block_table("emtt", "error", "tab:heurpm-emtt", r"Predicted combined error $E_\beta(S)$ (percentage points) for EMTT under EMTT$_2$ on the per-model inputs. Rows are $\beta$, columns the token-reduction target as a percentage of the baseline. Every run meets its target; $\beta=0$ and $\beta=1$ bracket every intermediate row.", r"$\backslash$ $T$")
sets_table("emtt", "tab:heurpm-emtt-sets", r"Categories selected by EMTT$_2$ for EMTT (numbers as in Table~\ref{tab:heurpm-inputs}). Columns are token-reduction targets as a percentage of the baseline.", r"\%")
# ---- MILP summary
rows = open(f"{S}/milp/milp_summary_rows.tex").read().strip().split("\n")
ms = json.load(open(f"{S}/milp/milp_summary.json")); npm = ms["qwen"]["tmeb"]["n"]; multi = sum(ms[f][k]["multi_optima"] for f in ms for k in ms[f]); dstrict = sum(ms[f]["emtt"]["delete_only_strict"] for f in ms); dtie = sum(ms[f]["emtt"]["delete_only_tie"] for f in ms); dbeat = sum(ms[f]["emtt"]["delete_only_beaten"] for f in ms)
rows = [r.replace("Qwen3-Coder-Next Q8\\_0", "Qwen3-Coder-Next").replace("GLM-4.5-Air Q5\\_K\\_M", "GLM-4.5-Air") for r in rows]
cap = (f"Agreement between each greedy heuristic and the exact MILP on the per-model instances, over {npm} configurations per model and problem ({2*npm} in total). "
       "Strict counts a run as agreeing only when it selects exactly the set the solver returned; tie-adjusted also counts a different set with the same optimal objective. "
       "Beaten counts the configurations in which the MILP objective is strictly better than the heuristic's; feasible counts heuristic selections that satisfy their budget or target. "
       f"All {multi} configurations with several optimal sets are EMTT configurations, so the two TMEB columns coincide. "
       f"With the delete-only cleanup instead of the swap pass, the EMTT columns read {dstrict}/{4*npm} and {dtie}/{4*npm}, with {dbeat} beaten.")
L.append("\\begin{table}[htbp]\n\\centering\n\\caption{" + cap + "}\n\\label{tab:milppm-summary}\n\\small\n\\setlength{\\tabcolsep}{3pt}\n"
         "\\begin{tabular}{l cc cc cc c c}\n\\toprule\n& \\multicolumn{2}{c}{TMEB} & \\multicolumn{2}{c}{EMTT$_2$} & \\multicolumn{2}{c}{Overall} & & \\\\\n"
         "\\cmidrule(lr){2-3}\\cmidrule(lr){4-5}\\cmidrule(lr){6-7}\nModel & Strict & Tie-adj. & Strict & Tie-adj. & Strict & Tie-adj. & Beaten & Feasible \\\\\n\\midrule")
L += rows
L.append(r"\bottomrule" + "\n" + r"\end{tabular}" + "\n" + r"\end{table}" + "\n")
parts = [x for x in "\n".join(L).split("\\begin{table}[htbp]") if x.strip()]
for nm, p in zip(["tab_heurpm_inputs", "tab_heurpm_tmeb", "tab_heurpm_tmeb_sets", "tab_heurpm_emtt", "tab_heurpm_emtt_sets", "tab_milppm_summary"], parts):
    open(f"{OUTDIR}/{nm}.tex", "w").write("\\begin{table}[htbp]" + p)
print("written", len(parts), "tables")
