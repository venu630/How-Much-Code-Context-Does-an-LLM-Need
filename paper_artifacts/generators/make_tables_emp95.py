#!/usr/bin/env python3
"""LaTeX tables for Section 5 (empirical validation, bench95): summary table and one per-model configuration table."""
import csv, json
from pathlib import Path
R = Path("server/results"); OUT = Path("../files"); FAM = ["qwen", "claude", "gpt", "glm"]
LAB = {"qwen": "Qwen3-Coder-Next", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini", "glm": "GLM-4.5-Air"}
COL = {"qwen": "cQwen", "claude": "cClaude", "gpt": "cGPT", "glm": "cGLM"}
S = json.load((R / "summary_final_tables.json").open())
# ---- summary table
L = [r"\begin{table}[htbp]", r"\centering",
     r"\caption{Empirical validation of the 240 selected configurations on the common-95 set. For each model and problem: configurations whose empirical error lies within the error budget (TMEB) or whose empirical token reduction reaches the target (EMTT$_2$), the mean signed and mean absolute difference between empirical and predicted error over the 30 configurations (empirical minus predicted, in percentage points), and the largest deviation of the measured token reduction from the additive prediction. Predicted values satisfy their constraint in all 240 configurations by construction.}",
     r"\label{tab:emp95-summary}", r"\small", r"\setlength{\tabcolsep}{5pt}", r"\renewcommand{\arraystretch}{1.1}",
     r"\begin{tabular}{l l r r r r}", r"\toprule",
     r"Model & Problem & Constraint met & Mean diff.\ (pp) & Mean $|$diff.$|$ (pp) & Max token dev.\ (pp) \\", r"\midrule"]
for f in FAM:
    for prob, name in (("TMEB", "TMEB"), ("EMTT2", r"EMTT$_2$")):
        v = S[f"{f}_{prob}"]
        L.append(r"\cellcolor{%s}%s & %s & %d/30 & %+.2f & %.2f & %.2f \\" % (COL[f], LAB[f] if prob == "TMEB" else "", name, v["empirical_constraint_ok"], v["mean_error_diff_pp"], v["mean_abs_error_diff_pp"], v["max_abs_token_diff_pp"]))
    if f != "glm": L.append(r"\midrule")
tm = sum(S[f"{f}_TMEB"]["empirical_constraint_ok"] for f in FAM); em = sum(S[f"{f}_EMTT2"]["empirical_constraint_ok"] for f in FAM)
L += [r"\midrule", r"All & TMEB & %d/120 & & & \\" % tm, r"All & EMTT$_2$ & %d/120 & & & \\" % em, r"\bottomrule", r"\end{tabular}", r"\end{table}", ""]
(OUT / "tab_emp95_summary.tex").write_text("\n".join(L))
# ---- per-model configuration tables
def cats(s): return r"\{\}" if s == "(empty)" else s.replace("+", ",")
for f in FAM:
    t = list(csv.DictReader((R / f"{f}_final_results_tmeb.csv").open())); e = list(csv.DictReader((R / f"{f}_final_results_emtt.csv").open()))
    L = [r"\begin{table}[htbp]", r"\centering",
         r"\caption{%s: the 60 selected configurations and their empirical outcome. Left, TMEB under the error budget $E$: selected set (category numbers of Table~\ref{tab:ablation95-error-vs-tokens}), predicted error $E_\beta(S)$, empirical error of the combined variant on the 95 problems, and whether the empirical error stays within $E$. Right, EMTT$_2$ under the token target $\tau$: selected set, predicted and empirical error, measured token reduction, and whether it reaches $\tau$. $\{\}$ denotes the empty selection (the unablated prompt, 0\%% error by construction). Errors in percentage points of the 95 problems.}" % LAB[f],
         r"\label{tab:emp95-%s}" % f, r"\footnotesize", r"\setlength{\tabcolsep}{4pt}", r"\renewcommand{\arraystretch}{1.08}",
         r"\begin{tabular}{r r l r r c @{\hspace{10pt}} r l r r r c}", r"\toprule",
         r" & \multicolumn{5}{>{\columncolor{%s}}c}{TMEB} & \multicolumn{6}{>{\columncolor{%s}}c}{EMTT$_2$} \\" % (COL[f], COL[f]),
         r"\cmidrule(lr){2-6}\cmidrule(lr){7-12}",
         r"$\beta$ & $E$ & Set & Pred. & Emp. & $\le E$ & $\tau$ & Set & Pred. & Emp. & Red. & $\ge\tau$ \\", r"\midrule"]
    prev = None
    for rt, re_ in zip(t, e):
        assert rt["beta"] == re_["beta"]
        if prev is not None and rt["beta"] != prev: L.append(r"\midrule")
        prev = rt["beta"]
        L.append(r"%s & %s & %s & %.2f & %.2f & %s & %s & %s & %.2f & %.2f & %.2f & %s \\" % (
            rt["beta"], rt["Error budget (pp)"], cats(rt["Categories"]), float(rt["Predicted Error"]), float(rt["Empirical Error"]), "yes" if rt["Empirical error within budget"] == "yes" else r"\textbf{no}",
            re_["Token target (%)"], cats(re_["Categories"]), float(re_["Predicted Error"]), float(re_["Empirical Error"]), float(re_["Empirical Token %"]), "yes" if re_["Empirical reduction meets target"] == "yes" else r"\textbf{no}"))
    L += [r"\bottomrule", r"\end{tabular}", r"\end{table}", ""]
    (OUT / f"tab_emp95_{f}.tex").write_text("\n".join(L))
print("tables written")
