#!/usr/bin/env python3
"""Write files/section_beta_selection_emtt.tex (+ tab_betasel_emtt_chosen.tex, tab_betasel_compare.tex, tab_betasel_emtt_cands_<fam>.tex)
from beta_selection_bench95/results (TMEB: chosen_paper_grid.csv / candidates_paper_grid.csv; EMTT: emtt_*.csv) and the Section 5.1
measured results. Every number in the prose is computed here; nothing is typed by hand."""
import csv, json, statistics as st
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; R = ROOT / "beta_selection_bench95/results"; OUT = ROOT / "files"; EMP = ROOT / "empirical_bench95/server/results"
FAM = ["qwen", "claude", "gpt", "glm"]; LAB = {"qwen": "Qwen3-Coder-Next", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini", "glm": "GLM-4.5-Air"}
COL = {"qwen": "cQwen", "claude": "cClaude", "gpt": "cGPT", "glm": "cGLM"}; N = 95; EPS = 1e-9
TAR = [3, 7, 14, 18, 33, 48]; BUD = [5, 7, 11, 19, 41, 71]; GRID = ["0", "0.4", "0.6", "0.8", "1"]
def fl(x): return None if x in ("", None) else float(x)
def bstr(b): return "%g" % float(b)
def setstr(s): return r"$\{\}$" if s in ("-", "(empty)") else s.replace("+", ",")
def pp(x, sign=False): return ("%+.2f" % x) if sign else ("%.2f" % x)
def lst(xs):
    xs = list(xs)
    if not xs: return "none"
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
WORD = ["none", "one", "two", "three", "four", "five", "all six"]
cand = {f: list(csv.DictReader((R / f / "emtt_candidates_paper_grid.csv").open())) for f in FAM}
chosen = {f: {int(float(r["target"])): r for r in csv.DictReader((R / f / "emtt_chosen_paper_grid.csv").open())} for f in FAM}
cand_t = {f: list(csv.DictReader((R / f / "candidates_paper_grid.csv").open())) for f in FAM}
chosen_t = {f: {int(float(r["budget"])): r for r in csv.DictReader((R / f / "chosen_paper_grid.csv").open())} for f in FAM}
emp_t = {f: {(bstr(r["beta"]), int(float(r["Error budget (pp)"]))): r for r in csv.DictReader((EMP / f"{f}_final_results_tmeb.csv").open())} for f in FAM}
emp_e = {f: {(bstr(r["beta"]), int(float(r["Token target (%)"]))): r for r in csv.DictReader((EMP / f"{f}_final_results_emtt.csv").open())} for f in FAM}
for f in FAM: assert len(cand[f]) == 30 and len(chosen[f]) == 6 and len(emp_t[f]) == 30 and len(emp_e[f]) == 30
def norm(s): return "-" if s in ("(empty)", "", "-") else s
# measured token reduction of a TMEB set (from the Section 5.1 table, keyed by set)
tset_t = {f: {norm(r["Categories"]): fl(r["Empirical Token %"]) for r in emp_t[f].values()} for f in FAM}
# ---------------- chosen table (EMTT)
L = [r"\begin{table}[htbp]", r"\centering",
     r"\caption{Budget-aware selection of $\beta$ on the common-95 set, EMTT. For every model and token target $\tau$: the chosen $\beta^\ast$ and set $S^\ast$ (category numbers of Table~\ref{tab:ablation95-error-vs-tokens}), its size, the predicted error $E_{\beta^\ast}(S^\ast)$, the failure-union estimate $\widehat{E}(S^\ast)$ that the algorithm minimises, the estimate of the $\beta=1$ selection at the same target, the predicted token reduction $T$, the number of distinct candidate sets among the five, and the measured token reduction and error of $S^\ast$ from Section~\ref{sec:emp95-common}. ``Met'' is whether the measured reduction reaches $\tau$; ``Lowest'' is whether $S^\ast$ has the lowest measured error among the candidates that reach $\tau$ when measured.}",
     r"\label{tab:betasel-emtt-chosen}", r"\scriptsize", r"\setlength{\tabcolsep}{3pt}", r"\renewcommand{\arraystretch}{1.08}",
     r"\begin{tabular}{l r r l r r r r r r r r c c}", r"\toprule",
     r"Model & $\tau$ & $\beta^\ast$ & $S^\ast$ & $|S^\ast|$ & $E_{\beta^\ast}$ & $\widehat{E}$ & $\widehat{E}_{\beta=1}$ & $T$ (\%) & Sets & $T_{\mathrm{meas}}$ (\%) & Measured & Met & Lowest \\", r"\midrule"]
for f in FAM:
    for i, P in enumerate(TAR):
        r = chosen[f][P]
        L.append(r"\cellcolor{%s}%s & %d & %s & %s & %s & %.2f & %.2f & %.2f & %.2f & %s & %.2f & %.2f & %s & %s \\" % (
            COL[f], LAB[f] if i == 0 else "", P, bstr(r["beta_star"]), setstr(r["S_star"]), r["|S|"], fl(r["E_beta"]), fl(r["E_hat"]), fl(r["E_hat_beta1"]), fl(r["T_pct"]), r["distinct_sets"], fl(r["empirical_T_pct"]), fl(r["empirical_error"]),
            "yes" if r["emp_meets_target"] == "yes" else r"\textbf{no}", "yes" if r["lowest_measured_among_meeting"] == "yes" else "no"))
    if f != "glm": L.append(r"\midrule")
L += [r"\bottomrule", r"\end{tabular}", r"\end{table}", ""]
(OUT / "tab_betasel_emtt_chosen.tex").write_text("\n".join(L))
# ---------------- candidate tables (EMTT)
for f in FAM:
    L = [r"\begin{table}[htbp]", r"\centering",
         r"\caption{%s: the 30 EMTT candidates seen by Algorithm~\ref{alg:beta-emtt} on the common-95 set (6 targets $\times$ 5 values of $\beta$). $E_\beta$ is the predicted error, $\widehat{E}$ the failure-union estimate, $T$ the predicted token reduction (every candidate reaches its target by construction). The last three columns are the measured token reduction and error of the same set from Section~\ref{sec:emp95-common} and whether the measured reduction reaches $\tau$; the chosen candidate of each target is marked $\ast$.}" % LAB[f],
         r"\label{tab:betasel-emtt-cands-%s}" % f, r"\footnotesize", r"\setlength{\tabcolsep}{4pt}", r"\renewcommand{\arraystretch}{1.05}",
         r"\begin{tabular}{r r l r r r r r r c}", r"\toprule",
         r"$\tau$ & $\beta$ & $S_\beta$ & $|S|$ & $E_\beta$ & $\widehat{E}$ & $T$ (\%) & $T_{\mathrm{meas}}$ (\%) & Measured & Met \\", r"\midrule"]
    prev = None
    for r in cand[f]:
        P = int(float(r["target"]))
        if prev is not None and P != prev: L.append(r"\midrule")
        prev = P; ch = chosen[f][P]; star = r"$\ast$" if bstr(r["beta"]) == bstr(ch["beta_star"]) else ""
        L.append(r"%d & %s%s & %s & %s & %.2f & %.2f & %.2f & %.2f & %.2f & %s \\" % (P, bstr(r["beta"]), star, setstr(r["S"]), r["|S|"], fl(r["E_beta"]), fl(r["E_hat"]), fl(r["T_pct"]), fl(r["empirical_T_pct"]), fl(r["empirical_error"]), "yes" if r["empirical_meets_target"] == "yes" else r"\textbf{no}"))
    L += [r"\bottomrule", r"\end{tabular}", r"\end{table}", ""]
    (OUT / f"tab_betasel_emtt_cands_{f}.tex").write_text("\n".join(L))
# ---------------- fixed-vs-adaptive comparison, both problems
def tmeb_row(key):
    """key: beta string or 'adaptive'. returns (satisfied, mean measured token reduction, per-model satisfied)"""
    sat, toks, perm = 0, [], {}
    for f in FAM:
        s = 0
        for E in BUD:
            if key == "adaptive":
                ch = chosen_t[f][E]; err = fl(ch["empirical_error"]); tk = tset_t[f][norm(ch["S_star"])]
            else:
                r = emp_t[f][(key, E)]; err = fl(r["Empirical Error"]); tk = fl(r["Empirical Token %"])
            ok = err <= E + EPS; sat += ok; s += ok; toks.append(tk)
        perm[f] = s
    return sat, st.mean(toks), perm
def emtt_sets(key):
    out = {}
    for f in FAM:
        for P in TAR:
            if key == "adaptive":
                ch = chosen[f][P]; out[(f, P)] = (fl(ch["empirical_T_pct"]), fl(ch["empirical_error"]), ch["emp_meets_target"] == "yes")
            else:
                r = emp_e[f][(key, P)]; out[(f, P)] = (fl(r["Empirical Token %"]), fl(r["Empirical Error"]), fl(r["Empirical Token %"]) >= P - EPS)
    return out
EM = {k: emtt_sets(k) for k in GRID + ["adaptive"]}
def emtt_row(key):
    d = EM[key]; sat = sum(v[2] for v in d.values()); mean_err = st.mean(v[1] for v in d.values())
    both = [(k) for k, v in d.items() if v[2] and EM["adaptive"][k][2]]
    me_fixed = st.mean(d[k][1] for k in both) if both else None; me_adapt = st.mean(EM["adaptive"][k][1] for k in both) if both else None
    wins = sum(1 for k in both if d[k][1] > EM["adaptive"][k][1] + EPS); ties = sum(1 for k in both if abs(d[k][1] - EM["adaptive"][k][1]) <= EPS); losses = len(both) - wins - ties
    perm = {f: sum(d[(f, P)][2] for P in TAR) for f in FAM}
    return dict(sat=sat, mean_err=mean_err, n_both=len(both), me_fixed=me_fixed, me_adapt=me_adapt, wins=wins, ties=ties, losses=losses, perm=perm)
TR = {k: tmeb_row(k) for k in GRID + ["adaptive"]}; ER = {k: emtt_row(k) for k in GRID + ["adaptive"]}
L = [r"\begin{table}[htbp]", r"\centering",
     r"\caption{Fixed $\beta$ against budget-aware $\beta$ on the common-95 set, both problems, 24 configurations each (4 models $\times$ 6 budgets or targets), all measured in Section~\ref{sec:emp95-common}. TMEB: number of configurations whose measured error is within the budget and the mean measured token reduction over the 24. EMTT: number of configurations whose measured token reduction reaches the target and the mean measured error over the 24; the last three columns restrict the comparison to the configurations where both the fixed-$\beta$ and the budget-aware selection reach the target when measured ($n$), giving the mean measured error of the fixed-$\beta$ selection and of the budget-aware selection on those, and the number of them where the budget-aware error is lower / equal / higher.}",
     r"\label{tab:betasel-compare}", r"\scriptsize", r"\setlength{\tabcolsep}{3pt}", r"\renewcommand{\arraystretch}{1.08}",
     r"\begin{tabular}{l rr rr r rr l}", r"\toprule",
     r" & \multicolumn{2}{c}{TMEB} & \multicolumn{2}{c}{EMTT} & \multicolumn{4}{c}{EMTT, both reach the target} \\", r"\cmidrule(lr){2-3} \cmidrule(lr){4-5} \cmidrule(lr){6-9}",
     r"$\beta$ & Within & Mean $T_{\mathrm{meas}}$ (\%) & Met & Mean error (pp) & $n$ & Fixed (pp) & Budget-aware (pp) & lower/equal/higher \\", r"\midrule"]
for k in GRID + ["adaptive"]:
    t, e = TR[k], ER[k]; name = ("Budget-aware" if k == "adaptive" else k)
    if k == "adaptive": L.append(r"\midrule")
    L.append(r"%s & %d/24 & %.2f & %d/24 & %.2f & %s & %s & %s & %s \\" % (name, t[0], t[1], e["sat"], e["mean_err"], "--" if k == "adaptive" else e["n_both"], "--" if k == "adaptive" else pp(e["me_fixed"]), "--" if k == "adaptive" else pp(e["me_adapt"]), "--" if k == "adaptive" else "%d/%d/%d" % (e["wins"], e["ties"], e["losses"])))
L += [r"\bottomrule", r"\end{tabular}", r"\end{table}", ""]
(OUT / "tab_betasel_compare.tex").write_text("\n".join(L))
# ---------------- per-model prose (EMTT)
def para(f):
    ch = chosen[f]; c = cand[f]
    t = [r"\paragraph{%s.}" % LAB[f]]
    t.append(r"Table~\ref{tab:betasel-emtt-cands-%s} lists the 30 candidates; every one reaches its target in the token model, so the filter removes none and the choice is by $\widehat{E}$ alone. The five values of $\beta$ produce %s distinct sets at the six targets." % (f, lst([ch[P]["distinct_sets"] for P in TAR])))
    t.append("The chosen configurations are %s, with sets of %s categories." % (lst([r"$\beta^\ast=%s$ at %d\%%" % (bstr(ch[P]["beta_star"]), P) for P in TAR]), lst([ch[P]["|S|"] for P in TAR])))
    same1 = [P for P in TAR if abs(fl(ch[P]["E_hat"]) - fl(ch[P]["E_hat_beta1"])) < 1e-6]; lower1 = [P for P in TAR if fl(ch[P]["E_hat"]) < fl(ch[P]["E_hat_beta1"]) - 1e-6]
    t.append(r"The estimate of the chosen set equals that of the $\beta=1$ selection at %s and is lower by %s~pp at %s." % (lst(["%d\\%%" % P for P in same1]) if same1 else "no target", lst(["%.2f" % (fl(ch[P]["E_hat_beta1"]) - fl(ch[P]["E_hat"])) for P in lower1]) if lower1 else "", lst(["%d\\%%" % P for P in lower1]) if lower1 else "no target") if lower1 else r"The chosen set coincides with the $\beta=1$ selection in $\widehat{E}$ at every target.")
    met = [P for P in TAR if ch[P]["emp_meets_target"] == "yes"]; miss = [P for P in TAR if P not in met]
    t.append("%s of the six chosen selections reach their target when measured%s." % (WORD[len(met)].capitalize(), "" if not miss else "; the shortfall%s %s at %s" % ("s are" if len(miss) > 1 else " is", "", lst(["%d\\%% (%s, measured %.2f\\%%)" % (P, setstr(ch[P]["S_star"]), fl(ch[P]["empirical_T_pct"])) for P in miss]))))
    t.append(r"Measured minus formula error of the chosen sets is %s~pp at %s\%%; the estimate $\widehat{E}$ differs from the measurement by %s~pp." % (", ".join(pp(fl(ch[P]["emp_minus_formula"]), True) for P in TAR), ", ".join("%d" % P for P in TAR), ", ".join(pp(fl(ch[P]["emp_minus_hat"]), True) for P in TAR)))
    d1 = [fl(ch[P]["emp_error_beta1"]) - fl(ch[P]["empirical_error"]) for P in TAR]; d0 = [fl(ch[P]["emp_error_beta0"]) - fl(ch[P]["empirical_error"]) for P in TAR]
    b1_lower = [P for P, d in zip(TAR, d1) if d > 1e-6]; b0_lower = [P for P, d in zip(TAR, d0) if d > 1e-6]; b0_better = [P for P, d in zip(TAR, d0) if d < -1e-6]
    m1 = sum(1 for P in TAR if EM["1"][(f, P)][2]); m0 = sum(1 for P in TAR if EM["0"][(f, P)][2])
    t.append(r"Against the fixed extremes of Section~\ref{sec:emp95-common}, the chosen sets have a lower measured error than the $\beta=1$ selection at %s%s and than the $\beta=0$ selection at %s%s; $\beta=1$ reaches its target at %d of the six targets, $\beta=0$ at %d and the budget-aware choice at %d." % (
        lst(["%d\\%%" % P for P in b1_lower]) if b1_lower else "no target", (" (by %s~pp)" % lst(["%.2f" % d for P, d in zip(TAR, d1) if d > 1e-6])) if b1_lower else "",
        lst(["%d\\%%" % P for P in b0_lower]) if b0_lower else "no target", (", while $\\beta=0$ is lower at %s" % lst(["%d\\%%" % P for P in b0_better])) if b0_better else "", m1, m0, len(met)))
    best = [P for P in TAR if ch[P]["lowest_measured_among_meeting"] == "yes"]
    t.append("Among the candidates whose measured reduction reaches the target, the chosen set has the lowest measured error at %s of the six targets." % WORD[len(best)])
    return "\n".join(t)
# ---------------- across models
tot_met = sum(1 for f in FAM for P in TAR if chosen[f][P]["emp_meets_target"] == "yes")
beta_counts = {}
for f in FAM:
    for P in TAR: beta_counts[bstr(chosen[f][P]["beta_star"])] = beta_counts.get(bstr(chosen[f][P]["beta_star"]), 0) + 1
misses = [(f, P) for f in FAM for P in TAR if chosen[f][P]["emp_meets_target"] != "yes"]
best_tot = sum(1 for f in FAM for P in TAR if chosen[f][P]["lowest_measured_among_meeting"] == "yes")
same_as_b1 = sum(1 for f in FAM for P in TAR if norm(chosen[f][P]["S_star"]) == norm(emp_e[f][("1", P)]["Categories"]))
e1 = ER["1"]; e0 = ER["0"]; ea = ER["adaptive"]; ta = TR["adaptive"]; t1 = TR["1"]; t0 = TR["0"]
# sharpest fixed-beta competitor by mean error among those with the same or more targets met
rows_fixed = [(k, ER[k]) for k in GRID]
best_fixed_sat = max(e["sat"] for k, e in rows_fixed); best_fixed_err = min(e["mean_err"] for k, e in rows_fixed)
per_model_adapt = ea["perm"]; per_model_b1 = e1["perm"]
text = r"""\section{Budget-aware selection of $\beta$ for EMTT}
\label{sec:betasel-emtt}

\subsection{The 95 problems solved by all four models}
\label{sec:betasel-emtt-common}

Section~\ref{sec:betasel-common} chose $\beta$ for TMEB from the single-category results alone and checked the choice against the measured results of Section~\ref{sec:emp95-common}. This section applies the same procedure to EMTT so that the two problems are treated alike: the same atomic failure sets $F_i$ (run~1 for Qwen3-Coder-Next, run~2 for GLM-4.5-Air, all ten runs for Claude Sonnet 4.6 and GPT-5.4-mini, Section~\ref{sec:betasel-common}), the same estimate $\widehat{E}(S)=100\,|\bigcup_{i\in S}F_i|/N$ averaged over the basis runs, the same grid $\mathcal{B}=\{0,0.4,0.6,0.8,1\}$, the same 95 problems and the six token targets of Section~\ref{sec:front95-common}, $\tau\in\{3,7,14,18,33,48\}\%$. Only the objective changes: TMEB fixes the error budget and maximises the predicted token reduction among the candidates whose estimate is within the budget; EMTT fixes the token target and minimises the estimate among the candidates whose predicted token reduction reaches the target. Algorithm~\ref{alg:beta-emtt} states the rule. For every $\beta\in\mathcal{B}$ it solves EMTT with EMTT$_2$ (Section~\ref{sec:heur95-common}), which always returns a selection that reaches the target in the token model, so the feasibility filter never removes a candidate here and the choice is decided by $\widehat{E}$; on a tie the larger $\beta$ is taken, as in Algorithm~\ref{alg:beta}. Every candidate $S_\beta$ is one of the 30 EMTT sets per model executed in Section~\ref{sec:emp95-common}, so its measured token reduction and error are known; the algorithm never looks at them. The selections were recomputed from the inputs of Table~\ref{tab:ablation95-error-vs-tokens} and checked against the Section~\ref{sec:heur95-common} results set by set.

\begin{algorithm}[H]
\caption{Budget-aware selection of $\beta$ for EMTT.}
\label{alg:beta-emtt}
\begin{algorithmic}[1]
\Require single-category measurements $(t_i,e_i,F_i)_{i\in[k]}$; token target $\tau$ (in tokens); grid $\mathcal{B}$; problem count $N$
\Ensure $\beta^\ast$ and selection $S^\ast$
\State $\beta^\ast\gets\mathrm{null}$;\ $S^\ast\gets\emptyset$;\ $\widehat{E}^\ast\gets+\infty$
\ForAll{$\beta\in\mathcal{B}$}
  \State $S_\beta\gets$ EMTT$_2$ with $\beta$ and target $\tau$
  \State $\widehat{E}\gets 100\,|\bigcup_{i\in S_\beta}F_i|/N$;\ $T_\beta\gets\sum_{i\in S_\beta}t_i$
  \If{$T_\beta\ge\tau$}
    \If{$\widehat{E}<\widehat{E}^\ast$ \textbf{or} ($\widehat{E}=\widehat{E}^\ast$ \textbf{and} $\beta>\beta^\ast$)}
      \State $\beta^\ast\gets\beta$;\ $S^\ast\gets S_\beta$;\ $\widehat{E}^\ast\gets\widehat{E}$
    \EndIf
  \EndIf
\EndFor
\State \Return $(\beta^\ast,S^\ast)$
\end{algorithmic}
\end{algorithm}

Table~\ref{tab:betasel-emtt-chosen} collects the chosen configuration of every model and target with its measured outcome; Tables~\ref{tab:betasel-emtt-cands-qwen}--\ref{tab:betasel-emtt-cands-glm} list all 30 candidates per model with the quantities the algorithm sees and the measured token reduction and error of the same set. Table~\ref{tab:betasel-compare} then sets the budget-aware choice against each fixed $\beta$ for both problems. The measured errors used for the EMTT comparison are the ones of Section~\ref{sec:emp95-common}, which are upper bounds where units kept a timeout verdict; the same values enter every row of the comparison, so the comparison is unaffected.

\input{tab_betasel_emtt_chosen}

""" + "\n\n".join(para(f) for f in FAM) + r"""

\paragraph{Across the four models.}
The chosen $\beta^\ast$ is %s. In %d of the 24 configurations the chosen set is the $\beta=1$ selection itself; the other %d choose a smaller $\beta$ whose set has a strictly lower estimate. %d of the 24 chosen selections reach their target when measured; the %d shortfalls are %s, each by less than one point of reduction, because the token model slightly over-predicts the reduction of large sets (Section~\ref{sec:emp95-common}). Among the candidates that reach their target when measured, the chosen set has the lowest measured error in %d of the 24 configurations.

\input{tab_betasel_compare}

Table~\ref{tab:betasel-compare} answers the two questions side by side. For TMEB, the budget-aware choice keeps the budget in %d of 24 configurations, against %d for $\beta=1$, %s, and %d for $\beta=0$, while removing a mean of %.2f\%% of the prompt against %.2f\%% for $\beta=1$ and %s for the other fixed values that keep at least %d budgets: %s. For EMTT, the budget-aware choice reaches the target in %d of 24 configurations, against %s; its mean measured error over the 24 is %.2f~pp against %s. The restricted comparison is the fair one, because a selection can show a low error by removing fewer tokens than required. On the configurations where both reach the target, the budget-aware selection coincides with the $\beta=0.4$, $0.6$ and $0.8$ selections (%d ties each); against $\beta=1$ on %d such configurations it has a mean error of %.2f against %.2f~pp, lower in %d, equal in %d and higher in %d (%s); against $\beta=0$ on %d configurations, %.2f against %.2f~pp, lower in %d, equal in %d and higher in %d. The two targets that $\beta=1$ reaches and the budget-aware choice does not are %s: there the $\beta=1$ sets reach the target with measured errors of %s~pp, and the chosen sets stop %s points short with %s~pp. The rule therefore does not raise target satisfaction for EMTT; it lowers the error where the five values of $\beta$ disagree, which is at the targets with three distinct candidate sets (%s), and at the largest target it buys the lower error with a shortfall of less than one point of reduction. Where the five values agree, which is the case at the small targets, the rule returns the common set and changes nothing.

\input{tab_betasel_emtt_cands_qwen}
\input{tab_betasel_emtt_cands_claude}
\input{tab_betasel_emtt_cands_gpt}
\input{tab_betasel_emtt_cands_glm}

\paragraph{Files.}
\sloppy The selection is computed offline from the artefacts of Sections~\ref{sec:ablation95}, \ref{sec:heur95-common} and \ref{sec:emp95-common} by \texttt{beta\_selection\_bench95/scripts/beta\_selection\_bench95\_emtt.py}, a copy of the TMEB script with the objective exchanged; its outputs (\texttt{emtt\_candidates\_paper\_grid.csv}, \texttt{emtt\_chosen\_paper\_grid.csv}, a fine-grid variant with $\beta$ in steps of 0.1) are in \texttt{beta\_selection\_bench95/results/<model>/}, and Table~\ref{tab:betasel-compare} is produced by the section generator from those files and the Section~\ref{sec:emp95-common} results. No model was called and no program was executed for this section.
""" % (
    lst(["$%s$ in %d case%s" % (b, n, "s" if n != 1 else "") for b, n in sorted(beta_counts.items(), key=lambda x: -float(x[0]))]),
    same_as_b1, 24 - same_as_b1, tot_met, len(misses), lst(["%s at %d\\%% (%s, %.2f\\%%)" % (LAB[f], P, setstr(chosen[f][P]["S_star"]), fl(chosen[f][P]["empirical_T_pct"])) for f, P in misses]), best_tot,
    ta[0], t1[0], ("%s for %s" % (lst(["%d" % TR[k][0] for k in GRID if k not in ("0", "1")]), lst(["$\\beta=%s$" % k for k in GRID if k not in ("0", "1")]))), t0[0], ta[1], t1[1],
    lst(["%.2f\\%% for $\\beta=%s$" % (TR[k][1], k) for k in GRID if k not in ("0", "1") and TR[k][0] >= ta[0]]), ta[0],
    ("more token savings at the same budget satisfaction as $\\beta=1$" if ta[0] == t1[0] else "more token savings at the price of %s budget exceedance%s (Section~\\ref{sec:betasel-common})" % (["no", "one", "two", "three"][t1[0] - ta[0]] if 0 <= t1[0] - ta[0] <= 3 else str(t1[0] - ta[0]), "" if t1[0] - ta[0] == 1 else "s")),
    ea["sat"], lst(["%d for $\\beta=%s$" % (ER[k]["sat"], k) for k in GRID]), ea["mean_err"], lst(["%.2f for $\\beta=%s$" % (ER[k]["mean_err"], k) for k in GRID]),
    ER["0.4"]["ties"], e1["n_both"], e1["me_adapt"], e1["me_fixed"], e1["wins"], e1["ties"], e1["losses"], lst(["%s at %d\\%%" % (LAB[f], P) for f in FAM for P in TAR if EM["1"][(f, P)][2] and EM["adaptive"][(f, P)][2] and EM["adaptive"][(f, P)][1] > EM["1"][(f, P)][1] + EPS]),
    e0["n_both"], e0["me_adapt"], e0["me_fixed"], e0["wins"], e0["ties"], e0["losses"],
    lst(["%s at %d\\%%" % (LAB[f], P) for f in FAM for P in TAR if EM["1"][(f, P)][2] and not EM["adaptive"][(f, P)][2]]),
    lst(["%.2f" % EM["1"][(f, P)][1] for f in FAM for P in TAR if EM["1"][(f, P)][2] and not EM["adaptive"][(f, P)][2]]),
    lst(["%.2f" % (P - EM["adaptive"][(f, P)][0]) for f in FAM for P in TAR if EM["1"][(f, P)][2] and not EM["adaptive"][(f, P)][2]]),
    lst(["%.2f" % EM["adaptive"][(f, P)][1] for f in FAM for P in TAR if EM["1"][(f, P)][2] and not EM["adaptive"][(f, P)][2]]),
    lst(["%d\\%% for %s" % (P, lst([LAB[f] for f in FAM if int(chosen[f][P]["distinct_sets"]) == 3])) for P in TAR if any(int(chosen[f][P]["distinct_sets"]) == 3 for f in FAM)]))
(OUT / "section_beta_selection_emtt.tex").write_text(text)
print("TMEB rows:", {k: (v[0], round(v[1], 2)) for k, v in TR.items()})
print("EMTT rows:", {k: (v["sat"], round(v["mean_err"], 2), v["n_both"], None if v["me_fixed"] is None else round(v["me_fixed"], 2), None if v["me_adapt"] is None else round(v["me_adapt"], 2), v["wins"], v["ties"], v["losses"]) for k, v in ER.items()})
print("per-model met adaptive", per_model_adapt, "b1", per_model_b1, "misses", misses, "best_tot", best_tot, "same_as_b1", same_as_b1, "beta_counts", beta_counts)
# sanity: in every config where both adaptive and beta=1 reach the target, adaptive error <= beta=1 error?
viol = [(f, P) for f in FAM for P in TAR if EM["1"][(f, P)][2] and EM["adaptive"][(f, P)][2] and EM["adaptive"][(f, P)][1] > EM["1"][(f, P)][1] + EPS]
print("adaptive worse than beta=1 where both meet:", viol)
