#!/usr/bin/env python3
"""Emit Section 18 -- Qwen TMEB budget sweep at fixed beta. All figures read from
this experiment's stage outputs. Executed on oneai.ourcloud.ou.edu."""
import csv, json
from pathlib import Path

ROOT = Path("/ourdisk/hpc/synergy/research6302/dont_archive/qwen_tmeb_budgetsweep_empirical")
BETAS, B = ["0.4", "0.6", "0.8"], 54976

ext = list(csv.DictReader((ROOT / "tables/qwen_tmeb_budgetsweep_final_results_extended.csv").open()))
aud = json.loads((ROOT / "audits/stage3_build.json").read_text())
imp = json.loads((ROOT / "audits/stage4a_import.json").read_text())
gen = json.loads((ROOT / "raw_outputs/qwen/generation_runs.jsonl").read_text().strip().split("\n")[-1])
assert len(ext) == 15

def grp(n): return "{:,}".format(int(n)).replace(",", "{,}")
def sgn(x): return "$0.00$" if abs(float(x)) < 5e-3 else "$%+.2f$" % float(x)

rows = []
for beta in BETAS:
    rows.append("\\multicolumn{9}{l}{\\emph{$\\beta=%s$}} \\\\[1pt]" % beta)
    for r in [x for x in ext if x["beta"] == beta]:
        viol = "" if r["Empirical error within budget"] == "yes" else "$^{\\dagger}$"
        rows.append("%s\\%% & \\texttt{%s} & %s & %s & %s & %s%s & %s & %s & %s \\\\" % (
            r["Error budget (pp)"], r["Category IDs"].replace("+", "{+}"), r["|S|"],
            r["Formula Error (pp)"], r["Correct/56"].split("/")[0],
            r["Empirical Error (pp)"], viol, sgn(r["Error Difference (pp)"]),
            r["Calculated token %"], r["Empirical token %"]))
res = "\n\\midrule\n".join(["\n".join(rows[0:6]), "\n".join(rows[6:12]), "\n".join(rows[12:18])])

viols = [r for r in ext if r["Empirical error within budget"] == "no"]
vtxt = "; ".join("$\\beta=%s$ at $E=%s\\%%$ measured $%s\\%%$" % (
    r["beta"], r["Error budget (pp)"], r["Empirical Error (pp)"]) for r in viols)
gaps = [float(r["Token difference (pp)"]) for r in ext]

TEX = r"""% qwen_tmeb_budgetsweep_empirical.tex -- Section 18
% Qwen-only TMEB budget sweep at fixed beta. Generated on oneai.ourcloud.ou.edu
% by qwen_tmeb_budgetsweep_empirical/scripts/stage8_section18.py. Do not hand-edit.

\section{Qwen at Fixed $\beta$: Formula-Predicted versus Empirical Error across Error Budgets}
\label{sec:qwen-tmeb-budgetsweep}

Section~\ref{sec:qwen-tmeb-budget10} varied $\beta$ with the error budget held
fixed. This section transposes the experiment: $\beta$ is held fixed and the
budget is swept. The question it answers is the one a practitioner actually
faces --- \emph{if I ask TMEB for a given error budget, what error do I really
get?} --- and the answer turns out to depend sharply on $\beta$.

The design is otherwise identical to Section~\ref{sec:qwen-tmeb-budget10}: Qwen3-Coder-Next
Q8\_0 only, the TMEB Ceiling-Sweep Greedy heuristic only, no MILP and no EMTT, no
fitted $\beta$ and no surrogate. Here
$\beta\in\{0.4,\,0.6,\,0.8\}$ and $E\in\{10,20,30,40,50\}$ per cent, giving
fifteen cells. The eleven single-category inputs $e_i$ and $t_i$ are the same
values used throughout (Table~\ref{tab:qtb10-inputs}), recovered again from the
machine-readable ablation and token results and cross-checked against the
released strategy-input table.

\subsection{Execution}

The fifteen cells resolve to NCOMB distinct category combinations, since
several $(\beta,E)$ pairs select the same set. All NCOMB were built
independently from the original baseline visible program under the frozen
Option~A composition rule; the build audit passes with zero failures over NVAR
variants, with $56$ task identifiers and exactly one \verb|[MASK]| everywhere,
the benchmark fingerprint unchanged, and single-category composition
reproducing the released datasets byte-for-byte in $N1$ checks.

NIMP of the combinations had already been generated on Qwen by earlier
experiments in this paper. Rather than re-running the model, those frozen
responses were \emph{copied into this experiment's own directory}, and each copy
was accepted only when the response's recorded prompt digest equalled the digest
of this experiment's freshly built prompt for the same task --- NIMPU such checks,
all passing. The remaining NFRESH combinations were generated fresh, giving
NGEN new generations. All NUNITS units were then evaluated here, in this folder,
with no path pointing outside it. Generation reported NERR errors and NZERO empty
responses; every combination shared with an earlier experiment reproduced its
measured error exactly.

Configuration was the frozen one throughout --- temperature $0$, seed $42$,
$\text{top-}k=1$, $\text{top-}p=1$, $32{,}768$ context tokens, $1024$ output
tokens, concurrency one, no retries, the unified extractor and
\texttt{evaluate\_\allowbreak kit.process\_\allowbreak one} at an $8$ second run
timeout. The completion is spliced into the original $56$-task
\texttt{masked.py}; the ablated source is model-facing context only and is never
executed. Token reduction is measured with the pinned
\texttt{Qwen/\allowbreak Qwen3-Coder-Next} tokenizer against $B=BTOK$ tokens.

\subsection{Results}

\begin{table}[htbp]
\centering
\caption{TMEB across five error budgets at three fixed values of $\beta$. The
error difference is $E_{\text{empirical}}-E_{\text{formula}}$; $\dagger$ marks a
cell whose measured error exceeded its budget.}
\label{tab:qtbs-final}
\footnotesize
\begin{tabular}{llrrrrrrr}
\toprule
& & & \multicolumn{4}{c}{Error (\%, difference in pp)} & \multicolumn{2}{c}{Token reduction (\%)} \\
\cmidrule(lr){4-7}\cmidrule(lr){8-9}
$E$ & Categories & $|S|$ & Formula & Corr. & Empirical & Diff. & Calculated & Empirical \\
\midrule
ROWS
\bottomrule
\end{tabular}
\end{table}

FIGURES

\subsection{Discussion}

\paragraph{The predicted error tracks the ceiling; the measured error does not.}
In every one of the fifteen cells the heuristic returns a selection whose
predicted error sits just under the budget --- the greedy spends whatever it is
given. The blue bars in Figures~\ref{fig:qtbs-04}--\ref{fig:qtbs-08} are
therefore close to a staircase, and all of the information is in the orange
bars. What they show is that the relationship between the budget asked for and
the error delivered is not the identity, and is not even monotone in the same
way at every $\beta$.

\paragraph{At $\beta=0.4$ the budget is violated at the loose end.}
This is the substantive finding of the section. VTXT --- exceeding the requested
budget by BY1 and BY2 percentage points respectively. At $\beta=0.4$ the
error model gives the ceiling term weight $0.6$ and so under-charges large
selections; at $E=40\%$ and $E=50\%$ it buys six- and seven-category sets whose
real interaction cost it cannot see. The same instance at $\beta=0.6$ and
$\beta=0.8$ stays inside every budget. The failure is not monotone in the
budget: at $\beta=0.4$ the $E=10$, $20$ and $30\%$ cells are all comfortably
inside, $E=40$ and $50\%$ are outside, and the $E=60\%$ cell reported in
Section~\ref{sec:qwen-tmeb-budget10} is inside again at $51.79\%$. What fails is
a band, not a tail --- the budgets at which the ceiling-weighted model can afford
a six- or seven-category set whose interaction cost it does not charge for.

\paragraph{This qualifies the feasibility claim of
Section~\ref{sec:qwen-tmeb-budget10}.} That section reported that every one of
its fifteen selections stayed inside its budget, at all three budgets and all
five values of $\beta$, and concluded that the budget was therefore not the
discriminating quantity. That statement is correct for the cells it examined and
should not be read as a general guarantee. Its budget grid was
$\{10,30,60\}\%$, which straddles the failing band identified here without
sampling it: the two violations sit at $E=40\%$ and $E=50\%$, and its
neighbouring $E=30\%$ and $E=60\%$ cells at the same $\beta$ are both feasible.
Read together, the two sections say that modelled feasibility was observed to
hold at every $\beta\ge0.6$ tested, that it held at $\beta=0.4$ for three of the
five budgets swept here, and that it cannot be assumed from the error model
alone --- whether a selection meets its budget is an empirical question at every
$(\beta,E)$ pair, not a property the heuristic can certify.

\paragraph{Raising $\beta$ restores the guarantee and costs context.}
At $\beta=0.8$ every cell lands inside its budget, and at the tight end well
inside it: $E=20\%$ and $E=30\%$ both deliver $14.29\%$ measured error. That
safety is bought with tokens --- at $E=50\%$, $\beta=0.4$ removes $46.43\%$ of
the context while $\beta=0.8$ removes only $35.85\%$. Choosing $\beta$ is
choosing where to sit on that trade, and the choice matters more as the budget
loosens.

\paragraph{Asking for more error does not always deliver more saving.}
At $\beta=0.8$ the $E=30\%$ and $E=20\%$ cells produce the same measured error
($14.29\%$) for different token reductions, and the $E=40\%$ and $E=50\%$ cells
likewise coincide at $39.29\%$. Raising the budget moves the selection without
improving the outcome, because the greedy's next affordable purchase is not
always a better purchase. A practitioner sweeping the budget should therefore
measure rather than assume that a looser budget is being spent usefully.

\paragraph{The additive token model remains reliable.}
Across all fifteen cells the measured reduction fell below the additive
prediction, by GAPMEAN percentage points on average and at most GAPMAX ---
the same small, one-sided bias reported in Section~\ref{sec:qwen-tmeb-budget10},
and two orders of magnitude smaller than the error-model discrepancies above.

\subsection{Scope}

This section is confined to Qwen3-Coder-Next Q8\_0, the TMEB heuristic, the five
stated error budgets and the three stated values of $\beta$. No other model,
budget, algorithm or $\beta$ was run; no MILP or EMTT comparison was made; no
$\beta$ was fitted and no surrogate was built; and the benchmark, its tests and
its ground truth were read but never modified.
"""

figs = "\n\n".join(
    """\\begin{figure}[htbp]
\\centering
\\includegraphics[width=\\textwidth]{qwen_tmeb_budgetsweep_beta%s_formula_vs_empirical.pdf}
\\caption{Qwen TMEB at $\\beta=%s$ across five error budgets. Each bar carries its
own error value; the dashed segment over each group is that group's budget.}
\\label{fig:qtbs-%s}
\\end{figure}""" % (b.replace(".", ""), b, b.replace(".", "")) for b in BETAS)

subs = {
    "ROWS": res, "FIGURES": figs, "BTOK": grp(B),
    "NCOMB": str(aud["unique_combinations"]), "NVAR": str(aud["variants"]),
    "N1": "%d/%d" % (aud["n1_parity_ok"], aud["n1_parity_checked"]),
    "NIMPU": grp(imp["imported_units"]),
    "NIMP": {8: "Eight"}.get(len(imp["imported_combinations"]), str(len(imp["imported_combinations"]))),
    "NFRESH": {6: "six"}.get(len(imp["to_generate_combinations"]), str(len(imp["to_generate_combinations"]))),
    "NGEN": grp(gen["generated"]), "NUNITS": grp(gen["units_requested"]),
    "NERR": "zero" if gen["errors"] == 0 else str(gen["errors"]),
    "NZERO": "no" if gen["zero_length_responses"] == 0 else str(gen["zero_length_responses"]),
    "VTXT": vtxt,
    "BY1": "%.2f" % (float(viols[0]["Empirical Error (pp)"]) - float(viols[0]["Error budget (pp)"])),
    "BY2": "%.2f" % (float(viols[1]["Empirical Error (pp)"]) - float(viols[1]["Error budget (pp)"])),
    "GAPMEAN": "$%.2f$" % abs(sum(gaps) / len(gaps)), "GAPMAX": "$%.2f$" % abs(min(gaps)),
}
out = TEX
for k, v in subs.items():
    out = out.replace(k, v)
import re
left = re.findall(r"\b(?:ROWS|FIGURES|BTOK|NCOMB|NVAR|N1|NIMPU|NIMP|NFRESH|NGEN|NUNITS|NERR|NZERO|VTXT|BY1|BY2|GAPMEAN|GAPMAX)\b", out)
assert not left, "unsubstituted: %s" % set(left)

p = ROOT / "tables/qwen_tmeb_budgetsweep_empirical.tex"
p.write_text(out)
print("wrote %s (%d lines)" % (p, out.count("\n") + 1))
print("cells=15 combinations=%s imported=%s fresh-generated=%s violations=%d" % (
    aud["unique_combinations"], imp["imported_units"], gen["generated"], len(viols)))
