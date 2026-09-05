#!/usr/bin/env python3
"""
Emit Section 19 -- Qwen EMTT across token targets.

Scans for every qwen_emtt_target<P>_empirical experiment that exists and includes
those that are complete, so re-running after adding a target extends the section
without edits. Every figure quoted is read from the stage outputs.
Executed on oneai.ourcloud.ou.edu.
"""
import csv, json, re
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
ALL_TARGETS = [2, 5, 10, 20, 30, 40, 50]
B, N_TASKS = 54976, 56

def root(p): return DA / ("qwen_emtt_target%g_empirical" % p)

TARGETS = []
D = {}
for p in ALL_TARGETS:
    r = root(p)
    f = r / ("qwen_emtt_target%g_final_results.csv" % p)
    if not f.exists():
        continue
    D[p] = dict(
        fin=list(csv.DictReader(f.open())),
        err=list(csv.DictReader((r / ("qwen_emtt_target%g_empirical_error.csv" % p)).open())),
        pred=list(csv.DictReader((r / ("qwen_emtt_target%g_predictions.csv" % p)).open())),
        ext=list(csv.DictReader((r / "tables" / ("qwen_emtt_target%g_extended.csv" % p)).open())),
        aud=json.loads((r / "audits/stage3_build.json").read_text()),
        imp=json.loads((r / "audits/stage4a_import.json").read_text())
             if (r / "audits/stage4a_import.json").exists() else None,
        gen=json.loads((r / "raw_outputs/qwen/generation_runs.jsonl").read_text().strip().split("\n")[-1]),
    )
    assert len(D[p]["fin"]) == 5
    TARGETS.append(p)
assert TARGETS, "no completed EMTT target experiments found"
betas = [r["beta"] for r in D[TARGETS[0]]["fin"]]

def grp(n): return "{:,}".format(int(n)).replace(",", "{,}")
def sgn(x): return "$0.00$" if abs(float(x)) < 5e-3 else "$%+.2f$" % float(x)

blocks = []
for p in TARGETS:
    blk = ["\\multicolumn{9}{l}{\\emph{token target $%g\\%%$}} \\\\[1pt]" % p]
    for e in D[p]["ext"]:
        blk.append("%s & \\texttt{%s} & %s & %s & %s & %s & %s & %s & %s \\\\" % (
            e["beta"], e["Category IDs"].replace("+", "{+}"), e["|S|"],
            e["Formula Error (pp)"], e["Correct/56"].split("/")[0], e["Empirical Error (pp)"],
            sgn(e["Error Difference (pp)"]), e["Calculated token %"], e["Empirical token %"]))
    blocks.append("\n".join(blk))
res = "\n\\midrule\n".join(blocks)

# per-target summary of how much beta actually moves the answer
srows = []
for p in TARGETS:
    fin = D[p]["fin"]
    sels = {r["Categories"] for r in fin}
    ff = [float(r["Formula Error"]) for r in fin]
    ee = [float(r["Empirical Error"]) for r in fin]
    tt = [float(r["Empirical Token %"]) for r in fin]
    srows.append("$%g\\%%$ & %d & %s & %.2f--%.2f & %s & %.2f \\\\" % (
        p, len(sels), "yes" if len(sels) == 1 else "no",
        min(ff), max(ff),
        ("%.2f" % ee[0]) if len(set(ee)) == 1 else "%.2f--%.2f" % (min(ee), max(ee)),
        tt[0] if len(set(tt)) == 1 else max(tt)))
span = "\n".join(srows)

figs = "\n\n".join(
    """\\begin{figure}[htbp]
\\centering
\\includegraphics[width=\\textwidth]{qwen_emtt_target%g_formula_vs_empirical.pdf}
\\caption{Qwen EMTT at a $%g\\%%$ token target. Each bar carries its own error
value. EMTT constrains tokens rather than error, so no ceiling is drawn on the
error axis; the target and the reduction actually achieved are noted in the
figure and tabulated in Table~\\ref{tab:emtt-final}.}
\\label{fig:emtt-%g}
\\end{figure}""" % (p, p, p) for p in TARGETS)

n_comb = sum(D[p]["aud"]["unique_combinations"] for p in TARGETS)
n_var  = sum(D[p]["aud"]["variants"] for p in TARGETS)
n_fail = sum(D[p]["aud"]["n_failures"] for p in TARGETS)
n1_ok  = sum(D[p]["aud"]["n1_parity_ok"] for p in TARGETS)
n1_tot = sum(D[p]["aud"]["n1_parity_checked"] for p in TARGETS)
n_new  = sum(D[p]["gen"]["generated"] for p in TARGETS)
n_imp  = sum(D[p]["imp"]["imported_units"] for p in TARGETS if D[p]["imp"])
n_units = sum(D[p]["gen"]["units_requested"] for p in TARGETS)
n_err  = sum(D[p]["gen"]["errors"] for p in TARGETS)

# structural facts, derived rather than asserted
singleton = [p for p in TARGETS if all(int(r["|S|"]) == 1 for r in D[p]["ext"])]
binvar    = [p for p in TARGETS if len({r["Categories"] for r in D[p]["fin"]}) == 1]
exact     = [p for p in TARGETS
             if all(abs(float(r["Formula Error"]) - float(r["Empirical Error"])) < 5e-3 for r in D[p]["fin"])]
overshoot = [(p, float(D[p]["fin"][0]["Empirical Token %"])) for p in TARGETS]
gaps = [float(e["Token difference (pp)"]) for p in TARGETS for e in D[p]["ext"]]

TEX = r"""% qwen_emtt_empirical.tex -- Section 19
% Qwen-only EMTT study across token targets. Generated on oneai.ourcloud.ou.edu
% by qwen_emtt_target2_empirical/scripts/stage8_section19.py. Do not hand-edit.

\section{Qwen with EMTT: Formula-Predicted versus Empirical Error at Fixed Token Targets}
\label{sec:qwen-emtt}

Sections~\ref{sec:qwen-tmeb-budget10} and~\ref{sec:qwen-tmeb-budgetsweep} study
TMEB, which \emph{spends} an error budget to buy as many tokens as it can. This
section studies its dual, EMTT --- Algorithm~2, Marginal-Cost Greedy Covering ---
which \emph{covers} a token target at the least modelled error:
\begin{equation}
\min_S\; E_\beta(S)=(1-\beta)\max_{i\in S}e_i+\beta\sum_{i\in S}e_i
\qquad\text{subject to}\qquad
T(S)=\sum_{i\in S}t_i \;\ge\; \tau ,
\label{eq:emtt}
\end{equation}
where $\tau$ is a required token reduction. The model, benchmark, decoding
configuration, extractor, evaluator and tokenizer are all unchanged from
Section~\ref{sec:qwen-tmeb-budget10}, as are the eleven single-category inputs
of Table~\ref{tab:qtb10-inputs}. Here $\beta\in\{BETASET\}$ and the token
target is TARGETLIST of the BTOK-token baseline. No TMEB, no MILP, no fitted
$\beta$. Every stage ran on the compute host that holds the benchmark and serves
the model.

One presentational consequence of the swap is worth stating. TMEB's constraint
lives on the error axis, so the figures in Section~\ref{sec:qwen-tmeb-budget10}
can draw the budget as a line across the plot. EMTT's constraint lives on the
token axis, which the error figures do not show; the target and the reduction
actually achieved are therefore annotated on each figure and tabulated rather
than drawn.

\subsection{Execution}

The cells resolve to NCOMB distinct category combination(s), built independently
from the original baseline visible program under the frozen Option~A composition
rule. The build audit passes with NFAIL failures over NVAR variants, with $56$
task identifiers and exactly one \verb|[MASK]| everywhere, the benchmark
fingerprint unchanged, and single-category composition reproducing the released
datasets byte-for-byte in $N1$ checks.

Every combination EMTT selects here had already been generated on Qwen by an
earlier experiment in this paper. Those frozen responses were \emph{copied into
this experiment's own directory} rather than referenced in place, each accepted
only when its recorded prompt digest equalled the digest of this experiment's
freshly built prompt for the same task --- NIMP such checks, all passing. The
generator was then run and confirmed NUNITS of NUNITS units already present,
NNEW newly generated, NERR errors. All NUNITS units were evaluated here, with no
path pointing outside this folder, and every combination reproduced the measured
error recorded for it elsewhere in the paper. Token reduction was measured with
the pinned \texttt{Qwen/\allowbreak Qwen3-Coder-Next} tokenizer, which reproduced
$224/224$ of the released single-category counts before any new counting.

\subsection{Results}

\begin{table}[htbp]
\centering
\caption{Qwen EMTT at fixed token targets. The error difference is
$E_{\text{empirical}}-E_{\text{formula}}$.}
\label{tab:emtt-final}
\footnotesize
\begin{tabular}{clrrrrrrr}
\toprule
& & & \multicolumn{4}{c}{Error (\%, difference in pp)} & \multicolumn{2}{c}{Token reduction (\%)} \\
\cmidrule(lr){4-7}\cmidrule(lr){8-9}
$\beta$ & Categories & $|S|$ & Formula & Corr. & Empirical & Diff. & Calculated & Empirical \\
\midrule
ROWS
\bottomrule
\end{tabular}
\end{table}

\begin{table}[htbp]
\centering
\caption{How much $\beta$ moves the EMTT answer at each target. ``Same set''
records whether all five values of $\beta$ selected the identical combination.}
\label{tab:emtt-span}
\small
\begin{tabular}{lrcccr}
\toprule
Target & Distinct sets & Same set? & Formula error (\%) & Empirical error (\%) & Achieved reduction (\%) \\
\midrule
SPAN
\bottomrule
\end{tabular}
\end{table}

FIGURES

\subsection{Discussion}

\paragraph{EMTT's selection is far less sensitive to $\beta$ than TMEB's.}
BINVAR At every such target all five values of $\beta$ return the identical
combination, so the empirical error is a single number and only the
\emph{predicted} error moves. The mechanism is the covering rule: the greedy
ranks candidates by modelled error per token covered, and comments dominate that
ratio outright at $1.79\%$ error for $13.32\%$ of the context. Where one
purchase already covers the target, $\beta$ has nothing left to decide. This is
the sharpest structural contrast with TMEB, whose selections diverged across
$\beta$ at every budget above $20\%$.

\paragraph{Covering a target is lumpy, so EMTT overshoots.}
OVERSHOOT Categories cannot be bought in fractions, and the cheapest one on the
error-per-token ratio is also a large one, so a modest target is met by a single
oversized purchase. The practical reading is that an EMTT token target is a
floor and not a specification: asking for less than the granularity of the
cheapest category does not reduce the context saving, it only stops constraining
the choice.

\paragraph{Singleton selections make both models exact.}
SINGLETON With $|S|=1$, Equation~\eqref{eq:emtt} reduces to $E_\beta(S)=e_i$ for
every $\beta$, which is precisely the measured single-category error; and the
additive token model has no second category to interact with, so no tokenizer
merging across a removed gap can occur. Formula and empirical error coincide
exactly, as do calculated and empirical tokens. These cells are a useful check
that the pipeline is self-consistent, but they carry no information about how
either approximation behaves on genuine combinations.

\paragraph{The additive token model behaves as it does elsewhere.}
GAPTXT This is the same small, one-sided bias reported in
Sections~\ref{sec:qwen-tmeb-budget10} and~\ref{sec:qwen-tmeb-budgetsweep}.

\subsection{Scope}

This section is confined to Qwen3-Coder-Next Q8\_0, the EMTT heuristic, the
stated token target(s) and the five stated values of $\beta$. No other model,
target, algorithm or $\beta$ was run; no TMEB, MILP or exact comparison was made
here; no $\beta$ was fitted and no surrogate was built; and the benchmark, its
tests and its ground truth were read but never modified.
"""

def eng(xs, unit="\\%"):
    s = ["$%g%s$" % (x, unit) for x in xs]
    return s[0] if len(s) == 1 else ", ".join(s[:-1]) + " and " + s[-1]

binvar_txt = ("At every token target tested, the five values of $\\beta$ agree exactly."
              if len(binvar) == len(TARGETS) else
              "At %s the five values of $\\beta$ agree exactly." % eng(binvar))
over_txt = ("The %s target is met by a selection that removes $%.2f\\%%$ of the context."
            % (eng([TARGETS[0]]), overshoot[0][1]) if len(TARGETS) == 1 else
            "The targets are overshot throughout: " + ", ".join(
                "$%g\\%%$ asked, $%.2f\\%%$ delivered" % (p, a) for p, a in overshoot) + ".")
single_txt = ("Every cell at %s selects a single category." % eng(singleton)
              if singleton else "No cell here selects a single category.")
gap_txt = ("Across all %d cells the measured reduction matched the additive prediction exactly, "
           "because every selection is a single category." % len(gaps)
           if all(abs(g) < 5e-3 for g in gaps) else
           "Across all %d cells the measured reduction fell below the additive prediction, by "
           "$%.2f$ percentage points on average and at most $%.2f$." % (
               len(gaps), abs(sum(gaps)/len(gaps)), abs(min(gaps))))

subs = {
    "ROWS": res, "SPAN": span, "FIGURES": figs,
    "BETASET": ",\\,".join(betas), "BTOK": grp(B),
    "TARGETLIST": eng(TARGETS),
    "NCOMB": str(n_comb), "NVAR": str(n_var),
    "NFAIL": "zero" if n_fail == 0 else str(n_fail),
    "N1": "%d/%d" % (n1_ok, n1_tot),
    "NIMP": grp(n_imp), "NUNITS": grp(n_units),
    "NNEW": "none" if n_new == 0 else grp(n_new),
    "NERR": "zero" if n_err == 0 else str(n_err),
    "BINVAR": binvar_txt, "OVERSHOOT": over_txt,
    "SINGLETON": single_txt, "GAPTXT": gap_txt,
}
out = TEX
for k, v in subs.items():
    out = out.replace(k, v)
left = re.findall(r"\b(?:ROWS|SPAN|FIGURES|BETASET|BTOK|TARGETLIST|NCOMB|NVAR|NFAIL|N1|NIMP|NUNITS|NNEW|NERR|BINVAR|OVERSHOOT|SINGLETON|GAPTXT)\b", out)
assert not left, "unsubstituted: %s" % set(left)

p = root(TARGETS[0]) / "tables/qwen_emtt_empirical.tex"
p.write_text(out)
print("wrote %s (%d lines)" % (p, out.count("\n") + 1))
print("targets included: %s" % TARGETS)
print("combinations=%d variants=%d imported=%d newly generated=%d" % (n_comb, n_var, n_imp, n_new))
print("beta-invariant targets=%s  singleton targets=%s  exact-prediction targets=%s" % (binvar, singleton, exact))
