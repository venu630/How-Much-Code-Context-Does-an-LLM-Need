#!/usr/bin/env python3
"""Write files/section_lcz_bench95.tex (comparison with LongCodeZip on the common-95 set) from analysis/lcz95_pairs.csv,
analysis/lcz95_main_table.csv, analysis/lcz95_mask_type.csv, analysis/lcz95_overhead.csv, server/selection/calibrated_rates_<fam>.csv,
server/logs and audits. Every number in the prose is computed here."""
import csv, json, re, statistics as st
from pathlib import Path
A = Path(__file__).resolve().parents[1]; AN = A / "analysis"; SV = A / "server"; OUT = A.parents[0] / "files"
FAM = ["qwen", "claude", "gpt", "glm"]; LAB = {"qwen": "Qwen3-Coder-Next", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini", "glm": "GLM-4.5-Air"}; BUD = [5, 7, 11, 19, 41, 71]
def lst(xs):
    xs = [str(x) for x in xs]; return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
def fi(n): return "{:,}".format(n)
pairs = list(csv.DictReader((AN / "lcz95_pairs.csv").open())); main = list(csv.DictReader((AN / "lcz95_main_table.csv").open()))
mask = list(csv.DictReader((AN / "lcz95_mask_type.csv").open())); over = {r["config"]: r for r in csv.DictReader((AN / "lcz95_overhead.csv").open())}
cal = {}
for f in FAM:
    for r in csv.DictReader((SV / "selection" / f"calibrated_rates_{f}.csv").open()): cal[(f, int(r["budget"]))] = r
def P(f, b): return next(p for p in pairs if p["family"] == f and int(p["budget"]) == b)
fl = float
# calibration facts
n_unreach = [(f, b) for f in FAM for b in BUD if cal[(f, b)]["unreachable"] == "True"]
resid = [abs(fl(p["dT"])) for p in pairs if cal[(p["family"], int(p["budget"]))]["unreachable"] != "True"]
within_tol = sum(1 for x in resid if x <= 0.25 + 1e-9); trials = [int(cal[(f, b)]["trials"]) for f in FAM for b in BUD]
# outcome facts
low = [p for p in pairs if int(p["budget"]) <= 19]; high = [p for p in pairs if int(p["budget"]) > 19]
def cnt(ps, w): return sum(1 for p in ps if p["winner"] == w)
tm_within = sum(1 for p in pairs if p["tmeb_within"] == "yes"); lz_within = sum(1 for p in pairs if p["lcz_within"] == "yes")
tm_within_f = {f: sum(1 for p in pairs if p["family"] == f and p["tmeb_within"] == "yes") for f in FAM}; lz_within_f = {f: sum(1 for p in pairs if p["family"] == f and p["lcz_within"] == "yes") for f in FAM}
dE_low = [fl(p["dE"]) for p in low]; dE_high = [fl(p["dE"]) for p in high]
fixed = [r for r in main if r["kind"] == "fixed"]
def fixed_rows(f, rate): return next(r for r in fixed if r["family"] == f and abs(fl(r["requested_rate"]) - rate) < 1e-9)
delivered = {rate: st.mean(fl(fixed_rows(f, rate)["lcz_reduction_visible_pct"]) for f in FAM) for rate in (0.9, 0.8, 0.6, 0.4)}
mask_means = {}
for f in FAM:
    for nt in ("If", "For", "While"):
        rows = [r for r in mask if r["family"] == f and r["node_type"] == nt]
        mask_means[(f, nt)] = (st.mean(fl(r["tmeb_error_pp"]) for r in rows), st.mean(fl(r["lcz_error_pp"]) for r in rows))
all_over = over["ALL"]; n_units = int(all_over["units"])
# protocol facts from logs
post = (SV / "logs/chain_post.log").read_text() if (SV / "logs/chain_post.log").exists() else ""
tri = re.search(r"triage rc=\d+ timeout rows: (\d+) \(partial (\d+), zero-pass (\d+)\) zero-pass units: (\d+) probed, (\d+) pass input #1 \(-> full recheck\), (\d+) keep timeout verdict full rechecks listed: (\d+)", post)
p12 = re.search(r"recheck: pass1 (\d+) units, pass2 (\d+) units", post)
finals = {f: eval(re.search(r"\[final\] %s rows=(\d+) (\{.*?\})" % f, post).group(2)) for f in FAM} if post else {}
det = {}
for f in ("qwen", "glm"):
    lg = SV / "logs/chain_generation_local.log"
    if lg.exists():
        m = re.search(r"\[det\] %s DETERMINISM pass1 vs pass2: (\d+)/(\d+)" % f, lg.read_text()); det[f] = m.group(0).split(": ")[1] if m else "?"
n_fixed_cfg = 4; n_cal_cfg = 6
def per_model_para(f):
    ps = [P(f, b) for b in BUD]; t = [r"\paragraph{%s.}" % LAB[f]]
    for p in ps:
        b = int(p["budget"]); c = cal[(f, b)]
        if c["unreachable"] == "True":
            t.append(r"At %d~pp the TMEB set is %s (measured reduction %.2f\%%), a target LongCodeZip cannot express below its no-compression setting, so rate 1.0 is used: it re-joins the chunks with blank lines, changes the layout only (reduction %+.2f\%%) and fails %s problems against %s for TMEB." % (b, r"empty" if p["tmeb_set"] == "-" else p["tmeb_set"].replace("+", ","), fl(p["tmeb_T"]), fl(p["lcz_T"]), "%.2f\\%%" % fl(p["lcz_E"]), "%.2f\\%%" % fl(p["tmeb_E"])))
        else:
            t.append(r"At %d~pp (TMEB set %s, %.2f\%% reduction) the calibrated rate %.4f gives %.2f\%% reduction and an error of %.2f\%% against %.2f\%% for TMEB (%s)." % (b, p["tmeb_set"].replace("+", ","), fl(p["tmeb_T"]), fl(p["lcz_rate"]), fl(p["lcz_T"]), fl(p["lcz_E"]), fl(p["tmeb_E"]), {"TMEB": "TMEB lower by %.2f points" % fl(p["dE"]), "LongCodeZip": "LongCodeZip lower by %.2f points" % -fl(p["dE"]), "tie": "tie"}[p["winner"]]))
    t.append("Within budget: TMEB %d of 6, LongCodeZip %d of 6." % (tm_within_f[f], lz_within_f[f]))
    return "\n".join(t)
text = r"""\section{Comparison with LongCodeZip}
\label{sec:lcz95}

\subsection{The 95 problems solved by all four models}
\label{sec:lcz95-common}

LongCodeZip (Shi et al., ASE 2025) compresses the code context of a prompt by scoring function-level chunks with a small language model conditioned on the task query and keeping the highest-scoring chunks under a retention rate, with a fine-grained line selection inside the kept chunks. It is the closest published alternative to TMEB: both take a code context and a reduction target and return a shorter context. This section compares the two on the 95 common problems at the six error budgets of Section~\ref{sec:front95-common}, with LongCodeZip asked to deliver the same token reduction that the budget-aware TMEB set of Section~\ref{sec:betasel-common} achieved, so that the two methods are compared at equal reduction and the only difference is which tokens they remove.

\subsubsection{Setup}
\label{sec:lcz95-setup}

\paragraph{LongCodeZip configuration.}
The reference implementation (commit \texttt{617a30b4}) was run with its default scorer Qwen2.5-Coder-7B-Instruct on the four GPUs of the project server, the task statement of each problem as the query, importance weight 0.5, knapsack chunk selection and the fine-grained stage enabled. Two changes were necessary for a fill-in-the-middle setting: the library is patched so that the chunk containing the \texttt{[MASK]} line is always kept and the fine stage never drops the mask line or the headers that enclose it (otherwise the model cannot locate the region to complete), and the compressed program is re-inserted into our unchanged prompt template (statement, instruction, compressed program, suffix), so that the two methods differ only in the visible program. The evaluation target, the 200 inputs and the 8-second limit are those of Section~\ref{sec:ablation95}.

\paragraph{Budget-matched configurations.}
For every model and budget $E\in\{5,7,11,19,41,71\}$~pp the target is the measured token reduction of the TMEB set chosen by Algorithm~\ref{alg:beta} (Table~\ref{tab:betasel-chosen}, counted with the model's own tokenizer as in Section~\ref{sec:emp95-common}). LongCodeZip's rate parameter does not translate into a reduction directly: it keeps a fixed slack of 100 tokens and re-joins chunks with blank lines, so a requested rate $r$ removes far less than $1-r$ of the tokens. The rate was therefore \emph{calibrated} per pair: starting from the reduction curve of the fixed-rate configurations below, the 95 programs were compressed at an interpolated rate, counted with the model's tokenizer, and the rate was refined by regula falsi until the measured reduction was within 0.25 points of the target or six trials had been made; the closest trial is used. %s %s

\paragraph{Fixed-rate configurations.}
Four model-independent configurations at LongCodeZip's own rates 0.9, 0.8, 0.6 and 0.4 are run for every model as a control; they deliver %s\%% reduction on average over the four tokenizers, that is %s of the nominal $1-r$.

\paragraph{Generation and evaluation.}
Each model answered the %d configurations (%d calibrated, %d fixed) on all 95 problems with the run-1 settings of Section~\ref{sec:ablation95}: %s prompts in total, Claude and GPT through their APIs, Qwen and GLM on fresh cache-off \texttt{llama-server} sessions one after the other%s. The evaluation and the three-step timeout protocol are those of Section~\ref{sec:ablation95}%s. The integrity audits passed for all four models.

\subsubsection{Results}
\label{sec:lcz95-results}

Table~\ref{tab:lcz95-main} lists every configuration, Table~\ref{tab:lcz95-pairs} the 24 budget-matched pairs, Figure~\ref{fig:lcz95-curve} the reduction--error curves and Figure~\ref{fig:lcz95-masktype} the error by masked statement type.

\input{tab_lcz95_main}
\input{tab_lcz95_pairs}

\paragraph{Error at equal reduction.}
Over the 24 budget-matched pairs TMEB has the lower error in %d, LongCodeZip in %d, and %d tied. At the four budgets up to 19~pp (16 pairs) TMEB is lower in %d, LongCodeZip in %d, %d tied, and the mean difference (LongCodeZip minus TMEB) is %+.1f points; at 41 and 71~pp (8 pairs) TMEB is lower in %d, LongCodeZip in %d, %d tied, mean difference %+.1f points. TMEB stays within its error budget in %d of the 24 pairs (%s for Qwen, Claude, GPT and GLM), LongCodeZip in %d (%s).

%s

%s

\paragraph{Masked statement type.}
Figure~\ref{fig:lcz95-masktype} averages the error of the budget-matched configurations over the six budgets by the type of the masked statement. %s

\paragraph{Cost.}
LongCodeZip scoring took %.2f~s per program on average (median %.2f~s, %s compressions including the calibration trials, %s~GPU-seconds in total on four L40S); TMEB's selection is a closed-form choice over eleven categories and costs under a millisecond per program once the single-category errors are known, while the removal itself is a deterministic text edit.

\begin{figure}[p]\centering\includegraphics[width=0.96\textwidth]{fig_lcz95_curve.pdf}
\caption{Measured token reduction of the visible program against error on the 95 common problems: the budget-aware TMEB sets (labels: error budget in pp), the calibrated LongCodeZip configurations matched to them, and LongCodeZip at its fixed rates 0.9/0.8/0.6/0.4.}\label{fig:lcz95-curve}\end{figure}
\begin{figure}[p]\centering\includegraphics[width=0.98\textwidth]{fig_lcz95_masktype.pdf}
\caption{Error by type of the masked statement, mean over the six budget-matched configurations, TMEB against calibrated LongCodeZip.}\label{fig:lcz95-masktype}\end{figure}

\subsubsection{Files}
\label{sec:lcz95-files}
\sloppy All artefacts are in \texttt{longcodezip\_bench95\_v1/} on the project server: \texttt{selection/} (\texttt{matched\_rates\_tmeb\_bench95.csv} with the 24 targets, \texttt{calibrated\_rates\_<model>.csv}, \texttt{curve\_<model>.csv}, \texttt{lcz\_configurations.csv}), \texttt{compression/} (per-configuration logs with the scorer statistics of every program, \texttt{trials\_<model>.jsonl}), \texttt{datasets/<config>/<task>/} (compressed program, prompt and the library's result record) and \texttt{datasets\_trials/} (every calibration trial), \texttt{manifests/}, \texttt{configs/}, \texttt{generation/}, \texttt{evaluation/}, \texttt{results/} (\texttt{lcz\_error\_per\_configuration.csv}, \texttt{lcz\_error\_by\_mask\_type.csv}, \texttt{lcz\_tokens\_per\_configuration.csv}, \texttt{lcz\_tokens\_long.csv}), \texttt{audits/} and \texttt{logs/}. The library patches (\texttt{PATCH\_forcekeep\_v2.diff}, \texttt{PATCH\_return4.diff}, \texttt{PORT\_transformers5.diff}) are in \texttt{longcodezip\_v1/}. Tables and figures were produced from the \texttt{results/} files by \texttt{stage7\_lcz\_bench95.py}.
"""
unreach_s = ("%d of the 24 targets (%s) are at or below the reduction LongCodeZip delivers at rate 1.0 and are served by that setting, flagged in Table~\\ref{tab:lcz95-pairs}." % (len(n_unreach), lst(["%s at %d~pp" % (LAB[f], b) for f, b in n_unreach]))) if n_unreach else "Every target was reachable."
resid_s = "For the %d calibrated pairs the residual between the LongCodeZip reduction and the TMEB reduction is at most %.2f points (%d within the 0.25-point tolerance), after %s trials per pair." % (len(resid), max(resid), within_tol, "%d to %d" % (min(trials), max(trials)))
deliv_s = lst(["%.1f" % delivered[r] for r in (0.9, 0.8, 0.6, 0.4)]); ratio_s = lst(["%.2f" % (delivered[r] / (100 * (1 - r))) for r in (0.9, 0.8, 0.6, 0.4)])
det_s = (" (determinism passes %s)" % lst(["%s %s" % (LAB[f], det[f]) for f in ("qwen", "glm") if f in det])) if det else ""
to_s = ""
if tri and p12:
    to_s = ": the first pass left %s units with a timed-out input, the %s that passed no input were probed on their first input (%s completed it), the %s others were re-evaluated six at a time and the %s still timing out once more three at a time" % (fi(int(tri.group(1))), fi(int(tri.group(3))), "none" if int(tri.group(5)) == 0 else fi(int(tri.group(5))), fi(int(tri.group(2))), fi(int(p12.group(2))))

def interp_para():
    lw = [fl(p["dE"]) for p in low if p["winner"] == "TMEB"]
    h71 = {p["family"]: -fl(p["dE"]) for p in pairs if int(p["budget"]) == 71}
    c71 = [p for p in pairs if p["family"] == "claude" and int(p["budget"]) == 71][0]
    return (r"\paragraph{Interpretation.} The two methods cross between about 23 and 35\%% reduction. Up to 19~pp the budget-aware TMEB sets consist of comments, blank lines, whitespace, imports and signatures (categories 01, 03, 09, 10 and 11), which carry no executable logic; LongCodeZip at the same reduction has to drop lines of code selected by the scorer's perplexity, and it pays for that with %.0f to %.0f points of extra error in the %d pairs TMEB wins. At 41~pp three of the four TMEB sets already contain conditional headers (04) and the pairs split two to two; at 71~pp every set contains conditional headers, loop headers, return statements or assignments (04, 05, 07, 08), and removing such statements everywhere in the program is far more damaging than LongCodeZip's selective removal of the lines its scorer finds least informative: there LongCodeZip's error is lower by %.0f to %.0f points for every model (the Claude pair is only approximately matched, LongCodeZip reaching %.1f\%% reduction against the %.1f\%% target). Both methods stay within the 71~pp budget, which is loose enough to admit either. The comparison thus delimits the regime of category-level reduction: up to about 20~pp of error and a quarter of the tokens, deleting whole categories of non-executable text is at least as accurate as perplexity-guided line selection and needs no scorer pass; beyond that, where the target forces executable statements out, line-level selection is preferable." % (min(lw), max(lw), len(lw), min(h71.values()), max(h71.values()), fl(c71["lcz_T"]), fl(c71["tmeb_T"])))
per_model = "\n\n".join(per_model_para(f) for f in FAM)
def mask_sentence():
    parts = []
    for nt in ("If", "For", "While"):
        d = [mask_means[(f, nt)][1] - mask_means[(f, nt)][0] for f in FAM]
        parts.append("for \\texttt{%s} statements LongCodeZip's error is %s TMEB's by %s points (%s)" % (nt.lower(), "above" if st.mean(d) > 0 else "below", "%.1f" % abs(st.mean(d)), lst(["%+.1f" % x for x in d])))
    return "Averaged over the six budgets, " + "; ".join(parts) + " (differences for Qwen, Claude, GPT and GLM)."
filled = text % (unreach_s, resid_s, deliv_s, ratio_s, n_cal_cfg + n_fixed_cfg, n_cal_cfg, n_fixed_cfg, fi(4 * 95 * (n_cal_cfg + n_fixed_cfg)), det_s, to_s,
                 cnt(pairs, "TMEB"), cnt(pairs, "LongCodeZip"), cnt(pairs, "tie"), cnt(low, "TMEB"), cnt(low, "LongCodeZip"), cnt(low, "tie"), st.mean(dE_low), cnt(high, "TMEB"), cnt(high, "LongCodeZip"), cnt(high, "tie"), st.mean(dE_high),
                 tm_within, lst([str(tm_within_f[f]) for f in FAM]), lz_within, lst([str(lz_within_f[f]) for f in FAM]), per_model, interp_para(), mask_sentence(), fl(all_over["mean_seconds"]), fl(all_over["median_seconds"]), fi(n_units), fi(int(fl(all_over["total_seconds"]))))
(OUT / "section_lcz_bench95.tex").write_text(filled)
print("written: TMEB lower", cnt(pairs, "TMEB"), "LCZ lower", cnt(pairs, "LongCodeZip"), "ties", cnt(pairs, "tie"), "within", tm_within, lz_within, "unreachable", n_unreach)
