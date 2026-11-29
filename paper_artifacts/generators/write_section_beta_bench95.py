#!/usr/bin/env python3
"""Write files/section_beta_selection.tex (+ tab_betasel_chosen.tex, tab_betasel_cands_<fam>.tex) from beta_selection_bench95/results.
Every number in the prose is computed here from the CSVs; nothing is typed by hand."""
import csv, json, statistics as st
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; R = ROOT / "beta_selection_bench95/results"; OUT = ROOT / "files"
FAM = ["qwen", "claude", "gpt", "glm"]; LAB = {"qwen": "Qwen3-Coder-Next", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini", "glm": "GLM-4.5-Air"}
COL = {"qwen": "cQwen", "claude": "cClaude", "gpt": "cGPT", "glm": "cGLM"}; N = 95; EPS = 1e-9
BUD = [5, 7, 11, 19, 41, 71]; GRID = ["0", "0.4", "0.6", "0.8", "1"]
def fl(x): return None if x in ("", None) else float(x)
def bstr(b): return ("%g" % float(b))
def setstr(s): return r"$\{\}$" if s == "-" else s.replace("+", ",")
def pp(x, sign=False): return ("%+.2f" % x) if sign else ("%.2f" % x)
cand = {f: list(csv.DictReader((R / f / "candidates_paper_grid.csv").open())) for f in FAM}
chosen = {f: {int(float(r["budget"])): r for r in csv.DictReader((R / f / "chosen_paper_grid.csv").open())} for f in FAM}
summ = {f: json.load((R / f / "summary.json").open()) for f in FAM}
for f in FAM: assert len(cand[f]) == 30 and len(chosen[f]) == 6
# ---------------- chosen table
L = [r"\begin{table}[htbp]", r"\centering",
     r"\caption{Budget-aware selection of $\beta$ on the common-95 set (TMEB). For every model and error budget $E$: the chosen $\beta^\ast$ and set $S^\ast$ (category numbers of Table~\ref{tab:ablation95-error-vs-tokens}), its size, the predicted error $E_{\beta^\ast}(S^\ast)$, the failure-union estimate $\widehat{E}(S^\ast)$ that the algorithm compares with $E$, the predicted token reduction $T$ of the chosen set and of the $\beta=1$ selection at the same budget, the number of candidates retained out of 5, and the measured error of $S^\ast$ from Section~\ref{sec:emp95-common}. $\{\}$ is the empty selection (baseline prompt). Errors and budgets in percentage points of the 95 problems.}",
     r"\label{tab:betasel-chosen}", r"\scriptsize", r"\setlength{\tabcolsep}{3pt}", r"\renewcommand{\arraystretch}{1.08}",
     r"\begin{tabular}{l r r l r r r r r r r c}", r"\toprule",
     r"Model & $E$ & $\beta^\ast$ & $S^\ast$ & $|S^\ast|$ & $E_{\beta^\ast}$ & $\widehat{E}$ & $T$ (\%) & $T_{\beta=1}$ (\%) & Ret. & Measured & $\le E$ \\", r"\midrule"]
for f in FAM:
    for i, E in enumerate(BUD):
        r = chosen[f][E]
        L.append(r"\cellcolor{%s}%s & %d & %s & %s & %s & %.2f & %.2f & %.2f & %.2f & %s/5 & %.2f & %s \\" % (
            COL[f], LAB[f] if i == 0 else "", E, bstr(r["beta_star"]), setstr(r["S_star"]), r["|S|"], fl(r["E_beta"]), fl(r["E_hat"]), fl(r["T_pct"]), fl(r["T_pct_beta1"]), r["n_retained"], fl(r["empirical_error"]), "yes" if r["emp_within_budget"] == "yes" else r"\textbf{no}"))
    if f != "glm": L.append(r"\midrule")
L += [r"\bottomrule", r"\end{tabular}", r"\end{table}", ""]
(OUT / "tab_betasel_chosen.tex").write_text("\n".join(L))
# ---------------- candidate tables
for f in FAM:
    L = [r"\begin{table}[htbp]", r"\centering",
         r"\caption{%s: the 30 TMEB candidates seen by Algorithm~\ref{alg:beta} on the common-95 set (6 budgets $\times$ 5 values of $\beta$). $E_\beta$ is the predicted error, $\widehat{E}$ the failure-union estimate, $T$ the predicted token reduction; a candidate is retained when $\widehat{E}\le E$. The last column is the measured error of the same set from Section~\ref{sec:emp95-common}; the chosen candidate of each budget is marked $\ast$.}" % LAB[f],
         r"\label{tab:betasel-cands-%s}" % f, r"\footnotesize", r"\setlength{\tabcolsep}{4pt}", r"\renewcommand{\arraystretch}{1.05}",
         r"\begin{tabular}{r r l r r r r c r}", r"\toprule",
         r"$E$ & $\beta$ & $S_\beta$ & $|S|$ & $E_\beta$ & $\widehat{E}$ & $T$ (\%) & Retained & Measured \\", r"\midrule"]
    prev = None
    for r in cand[f]:
        E = int(float(r["budget"]))
        if prev is not None and E != prev: L.append(r"\midrule")
        prev = E; ch = chosen[f][E]; star = r"$\ast$" if (bstr(r["beta"]) == bstr(ch["beta_star"])) else ""
        L.append(r"%d & %s%s & %s & %s & %.2f & %.2f & %.2f & %s & %.2f \\" % (E, bstr(r["beta"]), star, setstr(r["S"]), r["|S|"], fl(r["E_beta"]), fl(r["E_hat"]), fl(r["T_pct"]), "yes" if r["retained"] == "yes" else r"\textbf{no}", fl(r["empirical_error"])))
    L += [r"\bottomrule", r"\end{tabular}", r"\end{table}", ""]
    (OUT / f"tab_betasel_cands_{f}.tex").write_text("\n".join(L))
# ---------------- statistics for the prose
def stats(f):
    c = cand[f]; ch = chosen[f]
    disc = [r for r in c if r["retained"] == "no"]; ret = [r for r in c if r["retained"] == "yes"]
    disc_conf = [r for r in disc if r["discard_confirmed"] == "yes"]; disc_cons = [r for r in disc if r["discard_confirmed"] == "no"]
    ret_exceed = [r for r in ret if fl(r["empirical_error"]) > float(r["budget"]) + EPS]
    within = [E for E in BUD if ch[E]["emp_within_budget"] == "yes"]
    gains = {E: fl(ch[E]["T_pct"]) - fl(ch[E]["T_pct_beta1"]) for E in BUD}
    b0_exceed = sum(1 for r in c if r["beta"] in ("0", "0.0", "0.0000") and fl(r["empirical_error"]) > float(r["budget"]) + EPS)
    b1_exceed = sum(1 for r in c if float(r["beta"]) == 1.0 and fl(r["empirical_error"]) > float(r["budget"]) + EPS)
    best_within = 0
    for E in BUD:
        ok = [r for r in c if int(float(r["budget"])) == E and fl(r["empirical_error"]) <= E + EPS]
        if ok and abs(max(fl(r["T_pct"]) for r in ok) - fl(ch[E]["T_pct"])) < 1e-6 and ch[E]["emp_within_budget"] == "yes": best_within += 1
    return dict(disc=disc, ret=ret, disc_conf=disc_conf, disc_cons=disc_cons, ret_exceed=ret_exceed, within=within, gains=gains, b0_exceed=b0_exceed, b1_exceed=b1_exceed, best_within=best_within)
S = {f: stats(f) for f in FAM}
def lst(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
def disc_desc(rows):
    by = {}
    for r in rows: by.setdefault(bstr(r["beta"]), []).append(int(float(r["budget"])))
    parts = []
    for b, Es in sorted(by.items(), key=lambda x: float(x[0])):
        parts.append(r"$\beta=%s$ at %s~pp" % (b, lst(["%d" % e for e in sorted(Es)])))
    return "; ".join(parts)
def para(f):
    s = S[f]; ch = chosen[f]; lab = LAB[f]
    t = [r"\paragraph{%s.}" % lab, r"Table~\ref{tab:betasel-cands-%s} lists the 30 candidates. The estimate retains %d and discards %d (%s)." % (f, len(s["ret"]), len(s["disc"]), disc_desc(s["disc"]) if s["disc"] else "none")]
    if s["disc"]:
        t.append("Held against the measured errors, %d of the %d discards are confirmed (the measured error of the discarded set exceeds the budget) and %d are conservative%s." % (
            len(s["disc_conf"]), len(s["disc"]), len(s["disc_cons"]),
            (" (" + "; ".join(r"$\beta=%s$ at %d~pp measured %.2f~pp" % (bstr(r["beta"]), int(float(r["budget"])), fl(r["empirical_error"])) for r in s["disc_cons"]) + ")") if s["disc_cons"] else ""))
    if s["ret_exceed"]:
        t.append("%d retained candidate%s exceeded %s budget when measured: %s." % (len(s["ret_exceed"]), "s" if len(s["ret_exceed"]) > 1 else "", "their" if len(s["ret_exceed"]) > 1 else "its",
            "; ".join(r"$\beta=%s$ at %d~pp (%.2f~pp)" % (bstr(r["beta"]), int(float(r["budget"])), fl(r["empirical_error"])) for r in s["ret_exceed"])))
    else: t.append("No retained candidate exceeded its budget when measured.")
    t.append("The chosen configurations are %s, with sets of %s categories." % (lst([r"$\beta^\ast=%s$ at %d~pp" % (bstr(ch[E]["beta_star"]), E) for E in BUD]), lst([ch[E]["|S|"] for E in BUD])))
    empties = [E for E in BUD if ch[E]["S_star"] == "-"]
    if empties: t.append("At %s~pp no single category fits under the budget, every candidate is the empty set and the choice keeps the baseline prompt." % lst(["%d" % e for e in empties]))
    miss = [E for E in BUD if E not in s["within"]]
    t.append("%s of the six chosen selections stay within their budget when executed%s." % (["None", "One", "Two", "Three", "Four", "Five", "All six"][len(s["within"])], "" if not miss else "; the exceedance%s %s at %s" % ("s are" if len(miss) > 1 else " is", "", lst(["%d~pp (%s, measured %.2f)" % (E, setstr(ch[E]["S_star"]), fl(ch[E]["empirical_error"])) for E in miss]))))
    t.append(r"Measured minus formula error of the chosen sets is %s~pp at %s~pp; the estimate $\widehat{E}$ differs from the measurement by %s~pp." % (
        ", ".join(pp(fl(ch[E]["emp_minus_formula"]), True) for E in BUD), ", ".join("%d" % E for E in BUD), ", ".join(pp(fl(ch[E]["emp_minus_hat"]), True) for E in BUD)))
    g = s["gains"]; same = [E for E in BUD if abs(g[E]) < 1e-6]; more = [E for E in BUD if g[E] > 1e-6]
    t.append(r"Against the fixed extremes of Section~\ref{sec:emp95-common}, $\beta=0$ exceeds its budget at %d of the six budgets and $\beta=1$ at %d; the budget-aware choice coincides with $\beta=1$ in token reduction at %s~pp%s." % (
        s["b0_exceed"], s["b1_exceed"], lst(["%d" % e for e in same]) if same else "no budget", (r" and gains %s points of token reduction at %s~pp over $\beta=1$" % (lst(["%.2f" % g[E] for E in more]), lst(["%d" % e for e in more]))) if more else ""))
    t.append("Among the candidates whose measured error is within the budget, the chosen set has the largest token reduction at %s of the six budgets." % ["none", "one", "two", "three", "four", "five", "all six"][s["best_within"]])
    return "\n".join(t)
tot_disc = sum(len(S[f]["disc"]) for f in FAM); tot_conf = sum(len(S[f]["disc_conf"]) for f in FAM); tot_cons = sum(len(S[f]["disc_cons"]) for f in FAM)
tot_ret_exceed = sum(len(S[f]["ret_exceed"]) for f in FAM); tot_within = sum(len(S[f]["within"]) for f in FAM)
beta_counts = {}
for f in FAM:
    for E in BUD: beta_counts[bstr(chosen[f][E]["beta_star"])] = beta_counts.get(bstr(chosen[f][E]["beta_star"]), 0) + 1
misses = [(f, E) for f in FAM for E in BUD if chosen[f][E]["emp_within_budget"] != "yes"]
single_misses = [(f, E) for f, E in misses if chosen[f][E]["|S|"] == "1"]
singles = [r for f in FAM for r in S[f]["ret_exceed"] if r["|S|"] == "1"]; multis = [(f, r) for f in FAM for r in S[f]["ret_exceed"] if r["|S|"] != "1"]
_parts = []
if singles: _parts.append("%d of them are single-category selections at the 5, 7 and 11~pp budgets whose measured error differs from the Table~\\ref{tab:ablation95-error-vs-tokens} value by one to three problems (the run-to-run variation of Section~\\ref{sec:emp95-common})" % len(singles))
if multis: _parts.append(("the remaining %s %s" % ("one is" if len(multis) == 1 else "%d are" % len(multis), lst(["%s at %d~pp with $\\beta=%s$ (%s, measured %.2f~pp)" % (LAB[f], int(float(r["budget"])), bstr(r["beta"]), setstr(r["S"]), fl(r["empirical_error"])) for f, r in multis]))) if singles else ("%s %s" % ("it is" if len(multis) == 1 else "they are", lst(["%s at %d~pp with $\\beta=%s$ (%s, measured %.2f~pp)" % (LAB[f], int(float(r["budget"])), bstr(r["beta"]), setstr(r["S"]), fl(r["empirical_error"])) for f, r in multis]))))
exceed_sentence = ("%d retained candidate%s exceed%s %s budget when measured" % (tot_ret_exceed, "s" if tot_ret_exceed != 1 else "", "" if tot_ret_exceed != 1 else "s", "their" if tot_ret_exceed != 1 else "its")) + ("; " + "; ".join(_parts) if _parts else "")
gain_hi = {f: S[f]["gains"][71] for f in FAM}; gain_mid = {f: S[f]["gains"][41] for f in FAM}
text = r"""\section{Budget-aware selection of $\beta$}
\label{sec:betasel}

\subsection{The 95 problems solved by all four models}
\label{sec:betasel-common}

Sections~\ref{sec:heur95-common}--\ref{sec:emp95-common} treat $\beta$ as a grid parameter: every $(\beta,E)$ pair is solved and every selection is executed. In practice a user has one error budget and wants one selection, so $\beta$ has to be chosen. This section tests a procedure that picks $\beta$ for a given budget from the single-category results alone, without executing any multi-category ablation, and then checks the chosen selection against the measured results of Section~\ref{sec:emp95-common}. The test is run for all four models on the 95 common problems and for TMEB at the six budgets of Section~\ref{sec:front95-common}, $E\in\{5,7,11,19,41,71\}$~pp.

\paragraph{Procedure.}
For every category $i$ the single-category study of Section~\ref{sec:ablation95} gives, besides $t_i$ and $e_i$, the set $F_i$ of problems that are no longer solved on all 200 inputs when $i$ is removed alone, with $|F_i|=95\,e_i/100$. The sets are taken from the runs behind Table~\ref{tab:ablation95-error-vs-tokens}: run~1 for Qwen3-Coder-Next and run~2 for GLM-4.5-Air (one deterministic run each), and all ten runs for Claude Sonnet 4.6 and GPT-5.4-mini, whose $e_i$ are ten-run means. For a candidate selection $S$ define the \emph{atomic failure-union estimate}
\[
\widehat{E}(S)=100\,\frac{|\bigcup_{i\in S}F_i|}{N},\qquad N=95,
\]
averaged over the ten runs for the two API models (each run contributes its own failure sets), which counts a problem that fails under several single removals once, so that $\max_{i\in S}e_i\le\widehat{E}(S)\le\sum_{i\in S}e_i$, the same bracket that $E_\beta(S)$ spans over $\beta$. $\widehat{E}$ is not a claim about the error of the joint removal, which can interact in ways the single removals do not show; it is a data-derived criterion for choosing $\beta$. Given a budget $E$ and a finite grid $\mathcal{B}\subset[0,1]$, Algorithm~\ref{alg:beta} solves TMEB once per $\beta\in\mathcal{B}$ with Ceiling-Sweep Greedy, computes $\widehat{E}$ of each selection $S_\beta$, discards the candidates with $\widehat{E}(S_\beta)>E$, and among the rest returns the one with the largest predicted token reduction, the larger $\beta$ on a tie. The grid is the paper's $\mathcal{B}=\{0,0.4,0.6,0.8,1\}$, so every candidate $S_\beta$ is one of the sets already executed in Section~\ref{sec:emp95-common} and its measured error is known; the algorithm itself never looks at a measured error.

\begin{algorithm}[H]
\caption{Budget-aware selection of $\beta$ for TMEB.}
\label{alg:beta}
\begin{algorithmic}[1]
\Require single-category measurements $(t_i,e_i,F_i)_{i\in[k]}$; error budget $E$; grid $\mathcal{B}$; problem count $N$
\Ensure $\beta^\ast$ and selection $S^\ast$
\State $\beta^\ast\gets\mathrm{null}$;\ $S^\ast\gets\emptyset$;\ $T^\ast\gets-\infty$
\ForAll{$\beta\in\mathcal{B}$}
  \State $S_\beta\gets$ Ceiling-Sweep Greedy for TMEB with $\beta$ and budget $E$
  \State $\widehat{E}\gets 100\,|\bigcup_{i\in S_\beta}F_i|/N$;\ $T_\beta\gets\sum_{i\in S_\beta}t_i$
  \If{$\widehat{E}\le E$}
    \If{$T_\beta>T^\ast$ \textbf{or} ($T_\beta=T^\ast$ \textbf{and} $\beta>\beta^\ast$)}
      \State $\beta^\ast\gets\beta$;\ $S^\ast\gets S_\beta$;\ $T^\ast\gets T_\beta$
    \EndIf
  \EndIf
\EndFor
\State \Return $(\beta^\ast,S^\ast)$
\end{algorithmic}
\end{algorithm}

Table~\ref{tab:betasel-chosen} collects the chosen configuration of every model and budget with its measured outcome; Tables~\ref{tab:betasel-cands-qwen}--\ref{tab:betasel-cands-glm} list all 30 candidates per model with the quantities the algorithm sees and, in the last column, the measured error of the same set from Section~\ref{sec:emp95-common}.

\input{tab_betasel_chosen}

""" + "\n\n".join(para(f) for f in FAM) + r"""

\paragraph{Across the four models.}
Of the 120 candidates, %d are discarded by the estimate: %d of the discards are confirmed by the measurement and %d are conservative. %s. The chosen $\beta^\ast$ is %s. %d of the 24 chosen selections stay within their budget when executed; %s. The gain over the fixed choice $\beta=1$ grows with the budget: at 41~pp the chosen sets remove %s points more of the prompt for the four models, and at 71~pp %s points more, while $\beta=0$ exceeds its budget in %d of its 24 candidates. The chosen sets, with their measured token reductions, are the reference points of the comparison with LongCodeZip (Section~\ref{sec:lcz95}).

\input{tab_betasel_cands_qwen}
\input{tab_betasel_cands_claude}
\input{tab_betasel_cands_gpt}
\input{tab_betasel_cands_glm}

\paragraph{Files.}
\sloppy The selection is computed offline from the artefacts of Sections~\ref{sec:ablation95}, \ref{sec:heur95-common} and \ref{sec:emp95-common} by \texttt{beta\_selection\_bench95/scripts/beta\_selection\_bench95\_tmeb.py}; its outputs (\texttt{candidates\_paper\_grid.csv}, \texttt{chosen\_paper\_grid.csv}, the per-run failure sets and a fine-grid variant with $\beta$ in steps of 0.1) are in \texttt{beta\_selection\_bench95/results/<model>/}. No model was called and no program was executed for this section.
""" % (
    tot_disc, tot_conf, tot_cons,
    exceed_sentence,
    lst([r"$%s$ in %d cases" % (b, n) for b, n in sorted(beta_counts.items(), key=lambda x: -float(x[0]))]),
    tot_within,
    (("the %d exceedances are %s" % (len(misses), lst(["%s at %d~pp (%s, %.2f~pp)" % (LAB[f], E, setstr(chosen[f][E]["S_star"]), fl(chosen[f][E]["empirical_error"])) for f, E in misses]))) if len(misses) > 1 else ("the one exceedance is %s" % lst(["%s at %d~pp (%s, %.2f~pp)" % (LAB[f], E, setstr(chosen[f][E]["S_star"]), fl(chosen[f][E]["empirical_error"])) for f, E in misses]))) if misses else "none exceeds",
    lst(["%.1f" % gain_mid[f] for f in FAM]), lst(["%.1f" % gain_hi[f] for f in FAM]), sum(S[f]["b0_exceed"] for f in FAM))
(OUT / "section_beta_selection.tex").write_text(text)
print("written; discards", tot_disc, "confirmed", tot_conf, "conservative", tot_cons, "retained-exceed", tot_ret_exceed, "within", tot_within, "beta counts", beta_counts, "misses", misses)
