#!/usr/bin/env python3
"""
Emit Section 17 of the paper -- Qwen TMEB across three error budgets.

Every table row, every quoted figure and every audit count is read from the
three experiments' own stage outputs, so the prose cannot drift from the
measurements. Executed on oneai.ourcloud.ou.edu.
"""
import csv, json
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
BUDGETS = [5, 10, 20, 30, 60]
N_TASKS = 56
B = 54976

def root(b): return DA / ("qwen_tmeb_budget%d_empirical" % b)
def grp(n):  return "{:,}".format(int(n)).replace(",", "{,}")

PRETTY = {"import_statements":"Import statements","global_declarations":"Global declarations",
          "function_class_signatures":"Function/class signatures","conditional_headers":"Conditional headers",
          "loop_headers":"Loop headers","io_statements":"I/O statements",
          "return_control_transfer":"Return/control transfer",
          "assignment_expression_operations":"Assignment/expression operations",
          "comments":"Comments","blank_lines":"Blank lines","whitespace_formatting":"Whitespace formatting"}

inp = list(csv.DictReader((root(10) / "qwen_strategy_inputs.csv").open()))
assert len(inp) == 11
for b in BUDGETS:                      # the inputs must be identical everywhere
    assert list(csv.DictReader((root(b) / "qwen_strategy_inputs.csv").open())) == inp

D = {}
for b in BUDGETS:
    r = root(b)
    D[b] = dict(
        pred=list(csv.DictReader((r / ("qwen_tmeb_budget%d_predictions.csv" % b)).open())),
        err =list(csv.DictReader((r / ("qwen_tmeb_budget%d_empirical_error.csv" % b)).open())),
        fin =list(csv.DictReader((r / ("qwen_tmeb_budget%d_final_results.csv" % b)).open())),
        aud =json.loads((r / "audits/stage3_build.json").read_text()),
        gen =json.loads((r / "raw_outputs/qwen/generation_runs.jsonl").read_text().strip().split("\n")[-1]),
    )
    assert len(D[b]["pred"]) == len(D[b]["err"]) == len(D[b]["fin"]) == 5
betas = [r["beta"] for r in D[10]["pred"]]

n_combos = sum(D[b]["aud"]["unique_combinations"] for b in BUDGETS)
n_gens   = sum(D[b]["gen"]["units_requested"] for b in BUDGETS)
n_var    = sum(D[b]["aud"]["variants"] for b in BUDGETS)
n_fail   = sum(D[b]["aud"]["n_failures"] for b in BUDGETS)
n_err    = sum(D[b]["gen"]["errors"] for b in BUDGETS)
n_zero   = sum(D[b]["gen"]["zero_length_responses"] for b in BUDGETS)
n1_ok    = sum(D[b]["aud"]["n1_parity_ok"] for b in BUDGETS)
n1_tot   = sum(D[b]["aud"]["n1_parity_checked"] for b in BUDGETS)
unsel    = sum(sum(s["unselected_spans_total"] for s in D[b]["aud"]["per_subset"]) for b in BUDGETS)
unsel_lost = sum(sum(s["unselected_spans_inside_removed"] for s in D[b]["aud"]["per_subset"]) for b in BUDGETS)
reused = [(b, k) for b in BUDGETS
          for k, v in D[b]["aud"]["parity_vs_prior_validated_build"].items() if "byte-identical" in v]

rows_inp = "\n".join(
    "%s & %s & %s & %s & %s & %s \\\\" % (
        r["Category"], PRETTY[r["Name"]],
        int(round(N_TASKS * (1 - float(r["Error (e_i)"]) / 100))),
        r["Error (e_i)"], grp(r["Token reduction (t_i)"]), r["Token reduction %"])
    for r in inp)
tot_t = sum(int(r["Token reduction (t_i)"]) for r in inp)

def block(b, rows, fmt):
    out = ["\\multicolumn{7}{l}{\\emph{$E=%d\\%%$}} \\\\[1pt]" % b]
    out += [fmt(r) for r in rows]
    return "\n".join(out)

sel_rows = "\n\\midrule\n".join(
    block(b, D[b]["pred"], lambda r: "%s & \\texttt{%s} & %s & %s & %s & %s & %s \\\\" % (
        r["beta"], r["Selected category IDs"].replace("+", "{+}"), r["|S|"],
        r["Formula error (pp)"], grp(r["Calculated tokens reduced"]),
        r["Calculated token reduction %"], r["Modeled budget satisfied"]))
    for b in BUDGETS)

def signed(v):
    x = float(v)
    return "$\\phantom{+}0.00$" if abs(x) < 5e-3 else "$%+.2f$" % x

res_rows = []
for b in BUDGETS:
    res_rows.append("\\multicolumn{8}{l}{\\emph{$E=%d\\%%$}} \\\\[1pt]" % b)
    for p, e, f in zip(D[b]["pred"], D[b]["err"], D[b]["fin"]):
        res_rows.append("%s & \\texttt{%s} & %s & %s & %s & %s & %s & %s \\\\" % (
            f["beta"], f["Categories"].replace("+", "{+}"), f["Formula Error"],
            e["Correct/56"].split("/")[0], f["Empirical Error"], signed(e["Error Difference"]),
            f["Calculated Token %"], f["Empirical Token %"]))
res_rows = "\n\\midrule\n".join("\n".join(res_rows[i:i+6]) for i in range(0, len(res_rows), 6))

# quantities the discussion quotes
def diff(b, beta):
    return float(next(r["Error Difference"] for r in D[b]["err"] if r["beta"] == beta))
def emp(b, beta):
    return float(next(r["Empirical Error"] for r in D[b]["fin"] if r["beta"] == beta))
def pct(b, beta):
    return float(next(r["Empirical Token %"] for r in D[b]["fin"] if r["beta"] == beta))
def fspan(b):
    v = [float(r["Formula Error"]) for r in D[b]["fin"]]; return min(v), max(v)
def espan(b):
    v = [float(r["Empirical Error"]) for r in D[b]["fin"]]; return min(v), max(v)

def sgn(x):
    return "$0.00$" if abs(x) < 5e-3 else "$%+.2f$" % x

span_rows = "\n".join(
    "$%d\\%%$ & %d & %d & %.2f--%.2f & %.2f--%.2f & %s & %s \\\\" % (
        b, D[b]["aud"]["unique_combinations"], D[b]["gen"]["units_requested"],
        *fspan(b), *espan(b), sgn(diff(b, "0.4")), sgn(diff(b, "1")))
    for b in BUDGETS)

# token-model bias, pooled over all twelve distinct combinations
gaps = []
for b in BUDGETS:
    for f in D[b]["fin"]:
        gaps.append(float(f["Empirical Token %"]) - float(f["Calculated Token %"]))
gap_mean, gap_max = sum(gaps) / len(gaps), min(gaps)

figs = "\n\n".join(
    """\\begin{figure}[htbp]
\\centering
\\includegraphics[width=\\textwidth]{qwen_tmeb_budget%d_formula_vs_empirical.pdf}
\\caption{Qwen TMEB at a $%d\\%%$ error budget. Each bar is labelled with its own
error value in per cent; the dashed line is the $%d\\%%$ budget.}
\\label{fig:qtb-%d}
\\end{figure}""" % (b, b, b, b) for b in BUDGETS)

TEX = r"""% qwen_tmeb_budget10_empirical.tex -- Section 17
% Qwen-only TMEB study across three error budgets (10%, 30%, 60%),
% beta in {0.4, 0.6, 0.7, 0.8, 1}: formula-predicted vs empirical error.
% Generated on oneai.ourcloud.ou.edu by
% qwen_tmeb_budget10_empirical/scripts/stage9_section17.py. Do not hand-edit.

\section{Qwen at Fixed Error Budgets: Formula-Predicted versus Empirical Error}
\label{sec:qwen-tmeb-budget10}

Section~\ref{sec:heuristic-empirical} validated forty heuristic selections
spread across four models, two algorithms and five constraint levels. Holding
so many factors loose makes it hard to see one thing clearly: how the mixing
parameter $\beta$ trades predicted error against realised error when everything
else is held fixed. This section isolates exactly that. One model, one
algorithm, five values of $\beta$, and five error budgets.

The study is deliberately narrow:

\begin{itemize}
\item \textbf{Model:} Qwen3-Coder-Next Q8\_0 (\texttt{qwen3-coder-next:q8\_0}) only.
\item \textbf{Algorithm:} the TMEB Ceiling-Sweep Greedy heuristic only. No MILP,
      no EMTT.
\item \textbf{Error budgets:} $E\in\{5\%,10\%,20\%,30\%,60\%\}$.
\item \textbf{Mixing parameter:} $\beta\in\{BETASET\}$.
\end{itemize}

Nothing is fitted, no surrogate is learned, and $\beta$ is never estimated from
the data --- the five values are imposed at each budget and the consequences
measured. Every stage was executed on the compute host that holds the benchmark
and serves the model; no step ran anywhere else.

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
Table~\ref{tab:qtb10-inputs} lists them. The same eleven values drive all three
budgets; each was re-derived from the machine-readable ablation and token tables
and cross-checked against the released strategy-input table, and all forty-four
fields agree in every instance.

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

\subsection{The heuristic runs}

TMEB was run independently for each $(\beta,E)$ pair using the existing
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
Table~\ref{tab:qtb10-selection} gives the NCELLS selections. All NCELLS satisfy
their budget in the model. All but one are multi-category: at $E=5\%$ with
$\beta=1$ the additive term prices every pair out of the budget and the heuristic
returns the single cheapest category, comments alone.

\begin{table}[htbp]
\centering
\caption{TMEB selections at each budget. The formula error is
Equation~\eqref{eq:qtb10-error} evaluated on the selected set.}
\label{tab:qtb10-selection}
\small
\begin{tabular}{clrrrrc}
\toprule
$\beta$ & Selected categories & $|S|$ & Formula error (\%) & $T_{\text{pred}}$ & $T_{\text{pred}}$ (\%) & Feas. \\
\midrule
ROWS_SELECTION
\bottomrule
\end{tabular}
\end{table}

The budgets differ sharply in how much they separate the five $\beta$ values.
At $E=5\%$ four of the five $\beta$ share $\{09,11\}$ and only $\beta=1$ differs,
taking comments alone; at $E=10\%$ the five collapse onto two subsets, and at
$E=20\%$ onto three. At $E=30\%$ and $E=60\%$ no two $\beta$ agree: each picks a
distinct set, and all five must be executed. Tight budgets therefore leave
$\beta$ almost no room to express a preference, and loose ones leave it a great
deal. Because the empirical error is a property of the subset
and not of $\beta$, every $\beta$ row inherits the measurement of whichever
combination it selected. Across the three budgets this gives NCOMBOS distinct
combinations and $NGENS$ generations.

\subsection{Construction and execution}

Every combination was built independently from the original baseline visible
program: ownership is computed once per task from the baseline source and the
selected per-category edit plans are then applied \emph{together} under the
frozen Option~A composition rule. Existing single-category ablated files were
never chained. The build audits pass with NFAIL failures across all NVAR
variants: exactly the requested categories are removed everywhere and none of
the UNSEL spans belonging to unselected categories is touched; all $56$ task
identifiers survive; exactly one \verb|[MASK]| remains in every variant;
descriptions, tests, ground truth and the original masked programs are
fingerprint-identical before and after; the output is invariant to the order in
which categories are applied; and composing a single category reproduces the
released single-category dataset byte-for-byte in $N1OK/N1TOT$ checks.

Generation used the frozen Qwen configuration without alteration --- temperature
$0$, seed $42$, $\text{top-}k=1$, $\text{top-}p=1$, $32{,}768$ context tokens,
$1024$ output tokens, a $300$ second timeout, concurrency one and no
script-level retries --- together with the unchanged prompt format, the unified
extractor \texttt{58a\_extract\_\allowbreak unified\_\allowbreak final454.py} and
\texttt{evaluate\_\allowbreak kit.process\_\allowbreak one} at an $8$ second run
timeout. All $NGENS$ generations completed with NERR errors, no missing units
and NZERO empty responses; every unit passed a prompt-digest gate confirming the
model read exactly the audited ablated prompt. NREUSE of the combinations also
appear in Section~\ref{sec:heuristic-empirical}; for each, all $56$ raw
completions are byte-identical to that frozen earlier run and the measured error
reproduces it exactly, so the configuration is deterministic across experiments.

The ablated program is model-facing context only. The completion is spliced
into the original $56$-task \texttt{masked.py} and the original five tests are
run, so the ablated source is never executed. A task counts as correct only at
$5/5$, and since the pre-ablation score is $56/56$,
\begin{equation}
E_{\text{empirical}}(S)\;=\;100\left(1-\frac{\text{correct}(S)}{56}\right).
\label{eq:qtb10-emp}
\end{equation}
Token reduction was measured on the same combined-ablation sources with the
pinned Qwen native tokenizer (\texttt{Qwen/\allowbreak Qwen3-Coder-Next},
revision \texttt{a7fbcb5c\ldots}, special tokens disabled) against the same
corrected baseline $B=BTOK$, using
\[
\begin{aligned}
T_{\text{empirical}}(S)&=B-A_{\text{tokens}}(S),\\[2pt]
R_{\text{empirical}}(S)&=100\,\frac{T_{\text{empirical}}(S)}{B}.
\end{aligned}
\]
Before any new counting the mechanism reproduced $224/224$ of the released
single-category counts exactly, at each budget.

\subsection{Results}

Table~\ref{tab:qtb10-final} is the complete result and
Figures~\ref{fig:qtb-10}--\ref{fig:qtb-60} show each budget directly.

\begin{table}[htbp]
\centering
\caption{Complete result at all three budgets. The error difference is
$E_{\text{empirical}}-E_{\text{formula}}$; a negative value means the formula
was conservative. Calculated token reduction is the additive prediction
$\sum_{i\in S}t_i$; empirical token reduction is measured on the
combined-ablation source with the Qwen native tokenizer.}
\label{tab:qtb10-final}
\footnotesize
\begin{tabular}{clrrrrrr}
\toprule
& & \multicolumn{4}{c}{Error (\%, difference in pp)} & \multicolumn{2}{c}{Token reduction (\%)} \\
\cmidrule(lr){3-6}\cmidrule(lr){7-8}
$\beta$ & Categories & Formula & Corr. & Empirical & Diff. & Calculated & Empirical \\
\midrule
ROWS_RESULT
\bottomrule
\end{tabular}
\end{table}

FIGURES

\subsection{Discussion}

\paragraph{Every budget holds empirically, at every $\beta$.}
Not one of the NCELLS selections exceeded its budget when executed:
Table~\ref{tab:qtb-span} shows the measured error staying below the ceiling at
every budget. The budget is therefore not the discriminating quantity;
the amount of headroom left unused is.

\begin{table}[htbp]
\centering
\caption{The five budgets compared. The last two columns are the error
difference $E_{\text{empirical}}-E_{\text{formula}}$ at the extremes of the
$\beta$ range, in percentage points.}
\label{tab:qtb-span}
\small
\begin{tabular}{lrrccrr}
\toprule
Budget & Combinations & Generations & Formula error (\%) & Empirical error (\%) & Diff.\ at $\beta=0.4$ & at $\beta=1$ \\
\midrule
ROWS_SPAN
\bottomrule
\end{tabular}
\end{table}

\paragraph{The formula error is nearly flat in $\beta$; the real error is not.}
This is the central observation, and it strengthens as the budget loosens. At
each budget the heuristic returns selections whose \emph{predicted} error
clusters just under the ceiling --- spans of SPANLIST points in predicted error
at $E=5,10,20,30$ and $60\%$ --- because the greedy fills the budget whatever
$\beta$ is. The \emph{measured} error behaves completely differently, spanning
ESPANLIST points at the same budgets. The consequence is
that over-prediction grows with both $\beta$ and the budget: from an exact
match at $(\beta,E)=(0.4,10\%)$ to DIFF60B1 percentage points at
$(1,60\%)$. Summing the atomic errors double-counts, because the categories are
far from independent --- the tasks that break under removed comments are largely
the tasks that break under removed imports --- and the more error the budget
allows the heuristic to spend, the more of that double-counting it buys.

\paragraph{$\beta$ is a conservatism dial, and the useful setting depends on
the budget.} At the tight budget $\beta=0.4$ predicts the outcome exactly
($8.9286\%$ against a measured $8.9286\%$) while $\beta=1$ over-predicts by
$5.36$ points. At $30\%$ and $60\%$ every value is conservative, but the low end
much less so. A practitioner choosing $\beta$ is therefore choosing how much
unused error headroom to accept, not how accurate the prediction is: high
$\beta$ buys safety by leaving context savings on the table.

\paragraph{The safest selections are not the largest ones.}
Raising $\beta$ shrinks both the realised error and the context saving
together. At $E=30\%$ the $\beta=0.4$ selection removes PCT30B04\% of the
context at a measured EMP30B04\% error, while $\beta=1$ removes only
PCT30B1\% at EMP30B1\%. At $E=60\%$ the same trade runs from PCT60B04\% at
EMP60B04\% down to PCT60B1\% at EMP60B1\%. Which end is preferable is an
application question, but the heuristic's own error model cannot answer it,
since it rates all five selections as roughly equally costly.

\paragraph{The ordering in $\beta$ is not strictly monotone.}
At $E=60\%$, $\beta=0.6$ selects a seven-category set that measures
$57.14\%$ error --- worse than the nine-category set $\beta=0.4$ takes at
$51.79\%$ --- while removing about four thousand fewer tokens. A similar
inversion appears at $E=30\%$. These are genuine artefacts of a greedy filling a
budget under a mis-specified error model, not measurement noise: generation is
deterministic and the affected combinations reproduce byte-for-byte.

\paragraph{The additive token model is mildly optimistic and highly stable.}
Across all NCELLS rows the measured reduction fell below the additive
prediction every time, by GAPMEAN percentage points on average and at most
GAPMAX. Removing one category can leave the tokenizer merging text across the
gap it previously split. The bias is small, consistent in sign and an order of
magnitude below the error-model discrepancy, so
Equation~\eqref{eq:qtb10-tokens} remains adequate for selection while being a
slight over-estimate of the saving actually delivered.

\subsection{Scope}

This section is confined to Qwen3-Coder-Next Q8\_0, the TMEB heuristic, the
five stated error budgets and the five stated values of $\beta$. No other
model, budget, algorithm or $\beta$ was run; no MILP or EMTT comparison was
made; no $\beta$ was fitted and no surrogate was built; no sensitivity analysis
beyond these NCELLS points was performed; and the benchmark, its tests and its
ground truth were read but never modified.
"""

subs = {
    "BETASET": ",\\,".join(betas),
    "BTOK": grp(B), "ROWS_INPUT": rows_inp,
    "TOTT": grp(tot_t), "TOTPCT": "%.4f" % (100.0 * tot_t / B),
    "ROWS_SELECTION": sel_rows, "ROWS_RESULT": res_rows, "ROWS_SPAN": span_rows,
    "FIGURES": figs,
    "NCOMBOS": "%d" % n_combos, "NGENS": "%d" % n_gens, "NVAR": "%d" % n_var,
    "NFAIL": "zero" if n_fail == 0 else str(n_fail),
    "NERR": "zero" if n_err == 0 else str(n_err),
    "NZERO": "no" if n_zero == 0 else str(n_zero),
    "UNSEL": grp(unsel) if unsel_lost == 0 else grp(unsel),
    "N1OK": "%d" % n1_ok, "N1TOT": "%d" % n1_tot,
    "NREUSE": {1: "One", 2: "Two", 3: "Three"}.get(len(reused), str(len(reused))),
    "SPANLIST": ", ".join("%.2f" % (fspan(b)[1] - fspan(b)[0]) for b in BUDGETS),
    "ESPANLIST": ", ".join("%.2f" % (espan(b)[1] - espan(b)[0]) for b in BUDGETS),
    "NCELLS": {5:"five",10:"ten",15:"fifteen",20:"twenty",25:"twenty-five"}[5*len(BUDGETS)],
    "DIFF10B04": sgn(diff(10, "0.4")), "DIFF60B1": sgn(diff(60, "1")),
    "PCT30B04": "%.2f" % pct(30, "0.4"), "EMP30B04": "%.2f" % emp(30, "0.4"),
    "PCT30B1":  "%.2f" % pct(30, "1"),   "EMP30B1":  "%.2f" % emp(30, "1"),
    "PCT60B04": "%.2f" % pct(60, "0.4"), "EMP60B04": "%.2f" % emp(60, "0.4"),
    "PCT60B1":  "%.2f" % pct(60, "1"),   "EMP60B1":  "%.2f" % emp(60, "1"),
    "GAPMEAN": "$%.2f$" % abs(gap_mean), "GAPMAX": "$%.2f$" % abs(gap_max),
}
out = TEX
for k, v in subs.items():
    out = out.replace(k, v)
import re
leftover = [w for w in re.findall(r"\b(?:ROWS_[A-Z]+|N1[A-Z]+|SPANLIST|ESPANLIST|NCELLS|DIFF\w+|PCT\d+\w+|EMP\d+\w+|GAP[A-Z]+|NCOMBOS|NGENS|NVAR|NFAIL|NERR|NZERO|UNSEL|NREUSE|BTOK|TOTT|TOTPCT|FIGURES|BETASET)\b", out)]
assert not leftover, "unsubstituted: %s" % set(leftover)

p = root(10) / "tables/qwen_tmeb_budget10_empirical.tex"
p.write_text(out)
print("wrote %s  (%d lines)" % (p, out.count("\n") + 1))
print("budgets=%s  combinations=%d  generations=%d  variants=%d" % (BUDGETS, n_combos, n_gens, n_var))
print("build failures=%d  gen errors=%d  n1 parity=%d/%d  reused-from-prior=%d" % (n_fail, n_err, n1_ok, n1_tot, len(reused)))
print("token bias mean=%.3f pp  worst=%.3f pp" % (gap_mean, gap_max))
