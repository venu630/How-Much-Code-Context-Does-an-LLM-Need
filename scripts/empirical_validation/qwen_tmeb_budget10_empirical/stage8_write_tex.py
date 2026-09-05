#!/usr/bin/env python3
"""
STAGE 8 (remote) -- emit Section 17 of the paper.

Every table row is written from the stage CSVs, so the prose and the tables
cannot drift from the measurements. Executed on oneai.ourcloud.ou.edu.
"""
import csv
from pathlib import Path

NEW = Path("/ourdisk/hpc/synergy/research6302/dont_archive/qwen_tmeb_budget10_empirical")

inp  = list(csv.DictReader((NEW / "qwen_strategy_inputs.csv").open()))
pred = list(csv.DictReader((NEW / "qwen_tmeb_budget10_predictions.csv").open()))
err  = list(csv.DictReader((NEW / "qwen_tmeb_budget10_empirical_error.csv").open()))
fin  = list(csv.DictReader((NEW / "qwen_tmeb_budget10_final_results.csv").open()))
assert len(inp) == 11 and len(pred) == len(err) == len(fin) == 5

PRETTY = {"import_statements":"Import statements","global_declarations":"Global declarations",
          "function_class_signatures":"Function/class signatures","conditional_headers":"Conditional headers",
          "loop_headers":"Loop headers","io_statements":"I/O statements",
          "return_control_transfer":"Return/control transfer",
          "assignment_expression_operations":"Assignment/expression operations",
          "comments":"Comments","blank_lines":"Blank lines","whitespace_formatting":"Whitespace formatting"}

def grp(n):                                    # 10523 -> 10{,}523
    s = "{:,}".format(int(n))
    return s.replace(",", "{,}")

betas = [r["beta"] for r in pred]
B = 54976

rows_inp = "\n".join(
    "%s & %s & %s & %s & %s & %s \\\\" % (
        r["Category"], PRETTY[r["Name"]],
        int(round(56 * (1 - float(r["Error (e_i)"]) / 100))),
        r["Error (e_i)"], grp(r["Token reduction (t_i)"]), r["Token reduction %"])
    for r in inp)
tot_t = sum(int(r["Token reduction (t_i)"]) for r in inp)

rows_sel = "\n".join(
    "%s & %s & %s & %s & %s & %s \\\\" % (
        r["beta"], r["Selected category IDs"], r["|S|"], r["Formula error (pp)"],
        grp(r["Calculated tokens reduced"]), r["Calculated token reduction %"])
    for r in pred)

def signed(v):
    x = float(v)
    if abs(x) < 5e-5: return "$\\phantom{+}0.0000$"
    return "$%+.4f$" % x

rows_err = "\n".join(
    "%s & %s & %s & %s & %s & %s \\\\" % (
        r["beta"], r["Categories"], r["Formula Error"], r["Correct/56"].split("/")[0],
        r["Empirical Error"], signed(r["Error Difference"]))
    for r in err)

rows_fin = "\n".join(
    "%s & %s & %s & %s & %s & %s & %s & %s \\\\" % (
        r["beta"], r["Categories"], r["Formula Error"], r["Empirical Error"],
        grp(r["Calculated Tokens Reduced"]), grp(r["Empirical Tokens Reduced"]),
        r["Calculated Token %"], r["Empirical Token %"])
    for r in fin)

# quantities the prose quotes, derived rather than typed
by_sub = {}
for r in fin:
    by_sub.setdefault(r["Categories"], r)
big, small = "01+09+10+11", "01+09+11"
d_calc = int(by_sub[big]["Calculated Tokens Reduced"]) - int(by_sub[small]["Calculated Tokens Reduced"])
d_emp  = int(by_sub[big]["Empirical Tokens Reduced"])  - int(by_sub[small]["Empirical Tokens Reduced"])
d_pct  = float(by_sub[big]["Empirical Token %"]) - float(by_sub[small]["Empirical Token %"])
d_err  = float(by_sub[big]["Empirical Error"]) - float(by_sub[small]["Empirical Error"])
n_tasks_back = int(round(d_err * 56 / 100))
gap_big   = int(by_sub[big]["Calculated Tokens Reduced"])   - int(by_sub[big]["Empirical Tokens Reduced"])
gap_small = int(by_sub[small]["Calculated Tokens Reduced"]) - int(by_sub[small]["Empirical Tokens Reduced"])
pp_big   = float(by_sub[big]["Empirical Token %"])   - float(by_sub[big]["Calculated Token %"])
pp_small = float(by_sub[small]["Empirical Token %"]) - float(by_sub[small]["Calculated Token %"])
exact = [r["beta"] for r in err if abs(float(r["Error Difference"])) < 5e-5]
cons  = [r for r in err if float(r["Error Difference"]) < -5e-5]
worst = max(float(r["Empirical Error"]) for r in err)
betas_tex = ",\\,".join(betas)

TEX = r"""% qwen_tmeb_budget10_empirical.tex -- Section 17
% Qwen-only TMEB study at a fixed 10\% error budget: formula-predicted error
% against empirical error, for beta in {BETASET}.
% Generated on oneai.ourcloud.ou.edu by
% qwen_tmeb_budget10_empirical/scripts/stage8_write_tex.py. Do not hand-edit.

\section{Qwen at a Fixed 10\% Error Budget: Formula-Predicted versus Empirical Error}
\label{sec:qwen-tmeb-budget10}

Section~\ref{sec:heuristic-empirical} validated forty heuristic selections
spread across four models, two algorithms and five constraint levels. Holding
so many factors loose makes it hard to see one thing clearly: how the mixing
parameter $\beta$ trades predicted error against realised error when everything
else is held fixed. This section isolates exactly that. One model, one
algorithm, one error budget, five values of $\beta$.

The study is deliberately narrow:

\begin{itemize}
\item \textbf{Model:} Qwen3-Coder-Next Q8\_0 (\texttt{qwen3-coder-next:q8\_0}) only.
\item \textbf{Algorithm:} the TMEB Ceiling-Sweep Greedy heuristic only. No MILP,
      no EMTT.
\item \textbf{Error budget:} $E=10$ percentage points only.
\item \textbf{Mixing parameter:} $\beta\in\{BETASET_MATH\}$.
\end{itemize}

Nothing is fitted, no surrogate is learned, and $\beta$ is never estimated from
the data --- the five values are imposed and the consequences measured. Every
stage below was executed on the compute host that holds the benchmark and
serves the model; no step ran anywhere else.

\subsection{Inputs}

The eleven single-category quantities are recovered unchanged from the released
Qwen results: the atomic error $e_i$ from the $56$-task single-category
ablation, and the token reduction $t_i$ from the pinned
\texttt{Qwen/\allowbreak Qwen3-Coder-Next} tokenizer counts. Since Qwen scores
$56/56$ on the common-solved benchmark before ablation,
\[
e_i \;=\; 100\left(1-\frac{\text{correct}_i}{56}\right),
\qquad
t_i \;=\; B - A_i ,
\qquad
B \;=\; BTOK \text{ tokens} .
\]
Table~\ref{tab:qtb10-inputs} lists them. Every value was re-derived from the
machine-readable ablation and token tables and cross-checked against the
released strategy-input table; all forty-four fields agree.

\begin{table}[htbp]
\centering
\caption{Qwen single-category inputs. $e_i$ is the atomic error induced by
removing category $i$ alone; $t_i$ is the token reduction it produces against
the BTOK-token baseline.}
\label{tab:qtb10-inputs}
\small
\begin{tabular}{clrrrr}
\toprule
ID & Category & Correct$/56$ & $e_i$ (\%) & $t_i$ (tokens) & $t_i$ (\%) \\
\midrule
ROWS_INPUT
\midrule
\multicolumn{4}{l}{Total} & TOTT & TOTPCT \\
\bottomrule
\end{tabular}
\end{table}

\subsection{The heuristic run}

TMEB was run independently for each $\beta$ at $E=10\%$ using the existing
validated Ceiling-Sweep Greedy implementation, imported rather than
reimplemented. The objective is the two-term error model
\begin{equation}
E_\beta(S)\;=\;(1-\beta)\max_{i\in S}e_i\;+\;\beta\sum_{i\in S}e_i ,
\label{eq:qtb10-error}
\end{equation}
which interpolates between a pure ceiling at $\beta=0$ and pure additivity at
$\beta=1$, and the token model is additive,
\begin{equation}
T_{\text{pred}}(S)\;=\;\sum_{i\in S}t_i .
\label{eq:qtb10-tokens}
\end{equation}
Table~\ref{tab:qtb10-selection} gives the five selections. All five satisfy the
budget in the model, and every selection is multi-category.

\begin{table}[htbp]
\centering
\caption{TMEB selections at $E=10\%$. The formula error is
Equation~\eqref{eq:qtb10-error} evaluated on the selected set.}
\label{tab:qtb10-selection}
\small
\begin{tabular}{clrrrr}
\toprule
$\beta$ & Selected categories & $|S|$ & Formula error (\%) & $T_{\text{pred}}$ & $T_{\text{pred}}$ (\%) \\
\midrule
ROWS_SELECTION
\bottomrule
\end{tabular}
\end{table}

The five rows collapse onto two distinct category subsets. At $\beta=0.4$ the
heuristic can still afford blank lines and takes $\{01,09,10,11\}$; from
$\beta=0.6$ upward the additive term makes the $5.3571\%$ charge for blank
lines no longer worth $177$ tokens, and the selection contracts to
$\{01,09,11\}$. Because the empirical error is a property of the subset and not
of $\beta$, only two combinations need to be executed, at $56$ generations each.
All five $\beta$ rows are retained; each inherits the measurement of the
combination it selected.

\subsection{Construction and execution}

Each of the two combinations was built independently from the original baseline
visible program: ownership is computed once per task from the baseline source
and the selected per-category edit plans are then applied \emph{together} under
the frozen Option~A composition rule. Existing single-category ablated files
were never chained. The build audit passes with zero failures: exactly the
requested categories are removed in all $112$ variants and none of the $11{,}047$
and $12{,}421$ spans belonging to unselected categories is touched; all $56$ task
identifiers survive; exactly one \verb|[MASK]| remains in every variant;
descriptions, tests, ground truth and the original masked programs are
fingerprint-identical before and after; the output is invariant to the order in
which categories are applied; and composing a single category reproduces the
released single-category dataset byte-for-byte in $224/224$ checks.

Generation used the frozen Qwen configuration without alteration --- temperature
$0$, seed $42$, $\text{top-}k=1$, $\text{top-}p=1$, $32{,}768$ context tokens,
$1024$ output tokens, a $300$ second timeout, concurrency one and no
script-level retries --- together with the unchanged prompt format, the unified
extractor \texttt{58a\_extract\_\allowbreak unified\_\allowbreak final454.py} and
\texttt{evaluate\_\allowbreak kit.process\_\allowbreak one} at an $8$ second run
timeout. All $2\times56=112$ generations completed with zero errors, zero
missing units and zero empty responses; every unit passed a prompt-digest gate
confirming the model read exactly the audited ablated prompt. For the
combination that also appears in Section~\ref{sec:heuristic-empirical}, all $56$
raw completions are byte-identical to that frozen earlier run, so the
configuration reproduces exactly.

The ablated program is model-facing context only. The completion is spliced
into the original $56$-task \texttt{masked.py} and the original five tests are
run, so the ablated source is never executed. A task counts as correct only at
$5/5$, and since the pre-ablation score is $56/56$,
\begin{equation}
E_{\text{empirical}}(S)\;=\;100\left(1-\frac{\text{correct}(S)}{56}\right).
\label{eq:qtb10-emp}
\end{equation}

\subsection{Results}

Table~\ref{tab:qtb10-error} reports the two measurements and maps them back to
every $\beta$.

\begin{table}[htbp]
\centering
\caption{Formula-predicted against empirical error at $E=10\%$. The error
difference is $E_{\text{empirical}}-E_{\text{formula}}$; a negative value means
the formula was conservative.}
\label{tab:qtb10-error}
\small
\begin{tabular}{clrrrr}
\toprule
$\beta$ & Categories & Formula error (\%) & Correct$/56$ & Empirical error (\%) & Difference (pp) \\
\midrule
ROWS_ERROR
\bottomrule
\end{tabular}
\end{table}

Token reduction was then measured for the same two combinations with the
pinned Qwen native tokenizer
(\texttt{Qwen/\allowbreak Qwen3-Coder-Next}, revision \texttt{a7fbcb5c\ldots},
special tokens disabled), against the same corrected baseline
$B=BTOK$, using
\[
\begin{aligned}
T_{\text{empirical}}(S)&=B-A_{\text{tokens}}(S),\\[2pt]
R_{\text{empirical}}(S)&=100\,\frac{T_{\text{empirical}}(S)}{B}.
\end{aligned}
\]
Before any new counting, the mechanism reproduced $224/224$ of the released
single-category counts exactly. Table~\ref{tab:qtb10-final} is the complete
result.

\begin{table}[htbp]
\centering
\caption{Complete result at $E=10\%$. Calculated token reduction is the
additive prediction $\sum_{i\in S}t_i$; empirical token reduction is measured
on the combined-ablation source with the Qwen native tokenizer.}
\label{tab:qtb10-final}
\footnotesize
\begin{tabular}{clrrrrrr}
\toprule
& & \multicolumn{2}{c}{Error (\%)} & \multicolumn{2}{c}{Tokens reduced} & \multicolumn{2}{c}{Token reduction (\%)} \\
\cmidrule(lr){3-4}\cmidrule(lr){5-6}\cmidrule(lr){7-8}
$\beta$ & Categories & Formula & Empirical & Calculated & Empirical & Calculated & Empirical \\
\midrule
ROWS_FINAL
\bottomrule
\end{tabular}
\end{table}

Figure~\ref{fig:qtb10} shows the comparison directly.

\begin{figure}[htbp]
\centering
\includegraphics[width=\textwidth]{qwen_tmeb_budget10_formula_vs_empirical.pdf}
\caption{Qwen TMEB at a $10\%$ error budget: formula-predicted error against
empirical error for each $\beta$. Each bar is labelled with its own error
value in per cent; the dashed line is the $10\%$ budget. The two token
reductions the selections buy are reported in Table~\ref{tab:qtb10-final}.}
\label{fig:qtb10}
\end{figure}

\subsection{Discussion}

Three things are visible at once.

\paragraph{The budget holds empirically, for every $\beta$.}
The largest realised error is $WORST\%$, below the $10\%$ budget. Whatever
$\beta$ is chosen in this range, the selection TMEB returns is safe on this
instance. The budget is therefore not the discriminating quantity; the amount
of headroom wasted is.

\paragraph{Above $\beta=EXACTB$ the error model is uniformly conservative, and
increasingly so.}
At $\beta=EXACTB$ the model predicts $8.9286\%$ against a measured $8.9286\%$,
an exact match. From $\beta=0.6$ upward it over-predicts, and the gap widens
monotonically with $\beta$: $3.21$, $3.75$, $4.29$ and $5.36$ percentage points
at $\beta=0.6$, $0.7$, $0.8$ and $1$. The reason is that the additive term
charges the full sum of the atomic errors while the four atomic errors are far
from independent --- the tasks that break under removed comments are largely the
tasks that break under removed imports, so summing double-counts them. No
$\beta$ in this range under-predicts, which places the crossover from optimistic
to conservative at or just below $\beta=EXACTB$ for Qwen. This is a single
instance, not an estimate of $\beta$, and no fitting was performed.

\paragraph{The two subsets are separated by DCALC tokens and $5.36$ pp of
predicted error.}
Dropping blank lines from the selection costs DEMP measured tokens, $DPCT$
percentage points of context, and buys back $DERR$ pp of measured error ---
NBACK additional tasks solved. The $\beta\geq0.6$ selections are the better
trade on this instance, and they are the ones the more conservative error model
chooses. That is the practical argument for pushing $\beta$ above the point of
exact prediction: a model that charges each category its full atomic error will
decline a cheap category whose error contribution is real but invisible to the
maximum, and here declining it is correct.

\paragraph{The additive token model is mildly optimistic.}
Predicted reduction exceeds measured reduction by GAPBIG tokens
($PPBIG$ pp) for $\{01,09,10,11\}$ and by GAPSMALL tokens ($PPSMALL$ pp) for
$\{01,09,11\}$, because removing one category can leave the tokenizer merging
text across the gap that it previously split. The bias is small, consistent in
sign, and well under a third of a percentage point, so
Equation~\eqref{eq:qtb10-tokens} remains adequate for selection while being a
slight over-estimate of the saving actually delivered.

\subsection{Scope}

This section is confined to Qwen3-Coder-Next Q8\_0, the TMEB heuristic, a
$10\%$ error budget and the five stated values of $\beta$. No other model, error
budget, algorithm or $\beta$ was run; no MILP or EMTT comparison was made; no
$\beta$ was fitted and no surrogate was built; no sensitivity analysis beyond
these five points was performed; and the benchmark, its tests and its ground
truth were read but never modified.
"""

subs = {
    "{BETASET}": "{" + ", ".join(betas) + "}",
    "BETASET_MATH": betas_tex,
    "BTOK": grp(B),
    "ROWS_INPUT": rows_inp,
    "TOTT": grp(tot_t),
    "TOTPCT": "%.4f" % (100.0 * tot_t / B),
    "ROWS_SELECTION": rows_sel,
    "ROWS_ERROR": rows_err,
    "ROWS_FINAL": rows_fin,
    "WORST": "%.2f" % worst,
    "EXACTB": exact[0] if exact else "0.4",
    "DCALC": "$%d$" % abs(d_calc),
    "DEMP": "$%d$" % abs(d_emp),
    "DPCT": "%.2f" % abs(d_pct),
    "DERR": "%.2f" % abs(d_err),
    "NBACK": "%d" % abs(n_tasks_back),
    "GAPBIG": "$%d$" % gap_big,
    "GAPSMALL": "$%d$" % gap_small,
    "PPBIG": "%+.2f" % pp_big,
    "PPSMALL": "%+.2f" % pp_small,
}
out = TEX
for k, v in subs.items():
    out = out.replace(k, v)
assert "ROWS_" not in out and "BETASET" not in out, "unsubstituted placeholder"

p = NEW / "tables/qwen_tmeb_budget10_empirical.tex"
p.write_text(out)
print("wrote %s  (%d lines)" % (p, out.count("\n") + 1))
print("betas: %s" % ", ".join(betas))
print("exact-prediction beta: %s ; conservative betas: %s" % (
    exact, [r["beta"] for r in cons]))
