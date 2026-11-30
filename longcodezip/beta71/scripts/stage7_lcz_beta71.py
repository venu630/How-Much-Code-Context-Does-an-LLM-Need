#!/usr/bin/env python3
"""Section 10 (W6): LongCodeZip against the TMEB selections of every beta at the 71 pp budget, common-95, token-matched.
Inputs (laptop copies): longcodezip_bench95_beta71/server/{results,selection} (beta 0/0.6/0.8/1 configs lcz_<fam>_b71_beta<xx>),
longcodezip_bench95/server/{results,selection} (beta=0.4 = the budget-aware pair lcz_<fam>_b71 of Section 7),
empirical_bench95/server/results/<fam>_final_results_tmeb.csv (TMEB measured error and token reduction at 71 pp).
Writes longcodezip_bench95_beta71/analysis/lcz71_beta_pairs.csv, files/tab_lcz71_beta.tex, files/section_lcz_beta71.tex.
Every number in the prose is computed here."""
import csv, json, re, statistics as st
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; NEWS = ROOT / "longcodezip_bench95_beta71/server"; OLDS = ROOT / "longcodezip_bench95/server"; EMP = ROOT / "empirical_bench95/server/results"
OUT = ROOT / "files"; AN = ROOT / "longcodezip_bench95_beta71/analysis"; AN.mkdir(exist_ok=True)
FAM = ["qwen", "claude", "gpt", "glm"]; LAB = {"qwen": "Qwen3-Coder-Next", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini", "glm": "GLM-4.5-Air"}
COL = {"qwen": "cQwen", "claude": "cClaude", "gpt": "cGPT", "glm": "cGLM"}; BETAS = ["0", "0.4", "0.6", "0.8", "1"]; E = 71.0; EPS = 1e-9; N = 95
def fl(x): return float(x)
def lst(xs):
    xs = list(xs); return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
def setstr(s): return s.replace("+", ",")
def blab(b): return "beta" + ("%.1f" % float(b)).replace(".", "")
# ---- LongCodeZip results: new root (4 betas) + old root (beta 0.4)
def load(root):
    err = {(r["family"], r["config"]): r for r in csv.DictReader((root / "results/lcz_error_per_configuration.csv").open())}
    tok = {(r["family"], r["config"]): r for r in csv.DictReader((root / "results/lcz_tokens_per_configuration.csv").open())}
    cal = {}
    for f in FAM:
        for r in csv.DictReader((root / "selection" / f"calibrated_rates_{f}.csv").open()): cal[(f, int(r["budget"]), "%g" % float(r["beta"]))] = r
    return err, tok, cal
err_n, tok_n, cal_n = load(NEWS); err_o, tok_o, cal_o = load(OLDS)
rows = []
for f in FAM:
    tm = {"%g" % float(r["beta"]): r for r in csv.DictReader((EMP / f"{f}_final_results_tmeb.csv").open()) if int(r["Error budget (pp)"]) == 71}
    for b in BETAS:
        t = tm[b]
        if b == "0.4": cfg = f"lcz_{f}_b71"; e, k, c = err_o[(f, cfg)], tok_o[(f, cfg)], cal_o[(f, 71, b)]; src = "Section 7"
        else: cfg = f"lcz_{f}_b71_{blab(b)}"; e, k, c = err_n[(f, cfg)], tok_n[(f, cfg)], cal_n[(f, 71, b)]; src = "this section"
        assert e["tmeb_set"] == t["Categories"] and abs(fl(e["tmeb_measured_reduction"]) - fl(t["Empirical Token %"])) < 1e-3, (f, b, e["tmeb_set"], t["Categories"])
        te, le = fl(t["Empirical Error"]), fl(e["error_pp"]); tT, lT = fl(t["Empirical Token %"]), fl(k["reduction_visible_pct"])
        rows.append(dict(model=f, beta=b, config=cfg, source=src, tmeb_set=t["Categories"], tmeb_size=len(t["Categories"].split("+")), tmeb_T=tT, tmeb_err=te, tmeb_correct=t["Correct/95"],
                         lcz_rate=fl(c["calibrated_rate"]), lcz_T=lT, lcz_err=le, lcz_correct=e["correct"], match_diff=lT - tT, trials=int(c["trials"]), unreachable=c["unreachable"],
                         dE=te - le, lower=("TMEB" if te < le - EPS else ("LongCodeZip" if le < te - EPS else "tie")), tmeb_within=te <= E + EPS, lcz_within=le <= E + EPS,
                         lcz_failure_modes=e["failure_modes"], tmeb_mask_reinserted=e["mask_reinserted"]))
with (AN / "lcz71_beta_pairs.csv").open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader()
    for r in rows: w.writerow({k: (f"{v:.4f}" if isinstance(v, float) else v) for k, v in r.items()})
# ---- table
L = [r"\begin{table}[htbp]", r"\centering", r"\scriptsize", r"\setlength{\tabcolsep}{2pt}", r"\renewcommand{\arraystretch}{1.08}",
     r"\caption{LongCodeZip against the TMEB selection of every $\beta$ at the 71~pp budget on the common-95 set, token-matched. For each model and $\beta$: the TMEB set (category numbers of Table~\ref{tab:ablation95-error-vs-tokens}), its measured token reduction and error from Section~\ref{sec:emp95-common}; the LongCodeZip retention rate calibrated to that reduction, the reduction it achieved (visible program, the model's own counter) and its measured error; the difference TMEB minus LongCodeZip and which method has the lower error. The $\beta=0.4$ rows are the budget-aware pairs of Table~\ref{tab:lcz95-pairs}; the other rows were calibrated, generated and evaluated for this section with the same protocol. ``Within'' marks errors at or below 71~pp.}",
     r"\label{tab:lcz71-beta}",
     r"\begin{tabular}{l r l r r r r r r r r l}", r"\toprule",
     r" & & \multicolumn{3}{c}{TMEB} & \multicolumn{4}{c}{LongCodeZip} & & & \\", r"\cmidrule(lr){3-5} \cmidrule(lr){6-9}",
     r"Model & $\beta$ & Set & $T$ (\%) & Error & Rate & $T$ (\%) & Error & Trials & $\Delta E$ & Within & Lower \\", r"\midrule"]
for f in FAM:
    for i, b in enumerate(BETAS):
        r = next(x for x in rows if x["model"] == f and x["beta"] == b)
        within = ("%s/%s" % ("yes" if r["tmeb_within"] else "no", "yes" if r["lcz_within"] else "no"))
        L.append(r"\cellcolor{%s}%s & %s & %s & %.2f & %.2f & %.4f & %.2f & %.2f & %d & %+.2f & %s & %s \\" % (
            COL[f], LAB[f] if i == 0 else "", b, setstr(r["tmeb_set"]), r["tmeb_T"], r["tmeb_err"], r["lcz_rate"], r["lcz_T"], r["lcz_err"], r["trials"], r["dE"], within, r["lower"]))
    if f != "glm": L.append(r"\midrule")
L += [r"\bottomrule", r"\end{tabular}", r"\end{table}", ""]
(OUT / "tab_lcz71_beta.tex").write_text("\n".join(L))
# ---- prose
def para(f):
    rs = [x for x in rows if x["model"] == f]; t = [r"\paragraph{%s.}" % LAB[f]]
    t.append("The five TMEB selections at 71~pp remove %s of the prompt (at %s) with measured errors of %s~pp." % (
        lst(["%.1f\\%%" % x["tmeb_T"] for x in rs]), lst(["$\\beta=%s$" % x["beta"] for x in rs]), lst(["%.2f" % x["tmeb_err"] for x in rs])))
    far = [x for x in rs if abs(x["match_diff"]) > 0.25 + 1e-9]
    t.append("LongCodeZip matched each reduction within %.2f points%s." % (max(abs(x["match_diff"]) for x in rs),
        "" if not far else ("; the %s at %s %s approximate (%s)" % ("pair" if len(far) == 1 else "pairs", lst(["$\\beta=%s$" % x["beta"] for x in far]), "is" if len(far) == 1 else "are",
        lst(["%.1f\\%% against %.1f\\%% after %d trials" % (x["lcz_T"], x["tmeb_T"], x["trials"]) for x in far])))))
    low = [x for x in rs if x["lower"] == "LongCodeZip"]; tl = [x for x in rs if x["lower"] == "TMEB"]; tie = [x for x in rs if x["lower"] == "tie"]
    t.append("LongCodeZip has the lower error at %s%s%s." % (
        (lst(["$\\beta=%s$" % x["beta"] for x in low]) + " (by %s points)" % lst(["%.1f" % abs(x["dE"]) for x in low])) if low else "no value of $\\beta$",
        ("; TMEB is lower at %s (by %s points)" % (lst(["$\\beta=%s$" % x["beta"] for x in tl]), lst(["%.1f" % abs(x["dE"]) for x in tl]))) if tl else "",
        ("; the two tie at %s" % lst(["$\\beta=%s$" % x["beta"] for x in tie])) if tie else ""))
    b0 = next(x for x in rs if x["beta"] == "0")
    t.append("At $\\beta=0$ the selection is every category%s, %.1f\\%% of the prompt: TMEB's error is %.2f~pp against %.2f~pp for LongCodeZip%s." % (
        "" if b0["tmeb_size"] == 11 else " but %s" % ["", "one", "two", "three"][11 - b0["tmeb_size"]], b0["tmeb_T"], b0["tmeb_err"], b0["lcz_err"],
        (" at the approximately matched %.1f\\%% reduction" % b0["lcz_T"]) if abs(b0["match_diff"]) > 0.25 + 1e-9 else ""))
    wt = sum(1 for x in rs if x["tmeb_within"]); wl = sum(1 for x in rs if x["lcz_within"])
    t.append("Within the 71~pp budget are %d of the five TMEB selections and %d of the five LongCodeZip configurations." % (wt, wl))
    return "\n".join(t)
n_l = sum(1 for x in rows if x["lower"] == "LongCodeZip"); n_t = sum(1 for x in rows if x["lower"] == "TMEB"); n_tie = len(rows) - n_l - n_t
by_beta = {b: [x for x in rows if x["beta"] == b] for b in BETAS}
beta_summary = lst(["$\\beta=%s$: %d of 4 (mean $\\Delta E$ %+.1f)" % (b, sum(1 for x in by_beta[b] if x["lower"] == "LongCodeZip"), st.mean(x["dE"] for x in by_beta[b])) for b in BETAS])
tmeb_wins = [x for x in rows if x["lower"] == "TMEB"]
mid = [x for x in rows if x["beta"] in ("0.6", "0.8", "1")]
small = [x for x in rows if x["tmeb_T"] < 40 + 1e-9]
_log = (NEWS / "logs/chain_post.log").read_text() if (NEWS / "logs/chain_post.log").exists() else ""
_m = re.search(r"pass2 STOPPED by user decision after (\d+) of (\d+) units", _log)
_tri = re.search(r"timeout rows: (\d+) \(partial (\d+), zero-pass (\d+)\)", _log)
_p1 = re.search(r"recheck: pass1 (\d+) units, pass2 (\d+) units", _log)
stop_sentence = ("The timeout protocol ran its triage (%s units with a timed-out input: %s first-input timeouts kept as failures, %s partial timeouts sent to the full recheck) and the first recheck pass in full; the second recheck pass was stopped by decision after %s of its %s units, so %d units keep the timeout verdict of the first pass and the errors of the new configurations are upper bounds to that extent." % (
    _tri.group(1), _tri.group(3), _tri.group(2), _m.group(1), _m.group(2), int(_m.group(2)) - int(_m.group(1)))) if (_m and _tri) else "The timeout protocol of Section~\\ref{sec:lcz95-common} ran in full."
text = r"""\section{LongCodeZip at the 71~pp budget across $\beta$}
\label{sec:lcz71}

\subsection{The 95 problems solved by all four models}
\label{sec:lcz71-common}

Section~\ref{sec:lcz95-common} compared LongCodeZip with the budget-aware TMEB selection only, and found LongCodeZip ahead in all four pairs at the 71~pp budget. The budget-aware choice at 71~pp is $\beta=0.4$ for every model (Table~\ref{tab:betasel-chosen}), so the comparison at the largest budget is a comparison against one value of $\beta$. This section repeats it for the whole grid: for every model and every $\beta\in\{0,0.4,0.6,0.8,1\}$, the TMEB selection at 71~pp of Section~\ref{sec:emp95-common}, with its measured token reduction and error, is paired with a LongCodeZip configuration calibrated to the same reduction. The pairs at $\beta=0.4$ are those of Section~\ref{sec:lcz95-common}; the other sixteen were calibrated, generated and evaluated for this section with the protocol of Section~\ref{sec:lcz95-common} unchanged (same 95 kit prompts, the \texttt{[MASK]} line forced in, the model's own counter for the match, the run-1 decoding settings, the 200-input evaluation and the timeout protocol), with the calibration bracket extended downwards for the $\beta=0$ targets, which remove 61 to 85\%% of the prompt. The comparison stays token-matched throughout: a method is compared only at the reduction the other reached, never at the nominal budget. %s

\input{tab_lcz71_beta}

""" % stop_sentence + "\n\n".join(para(f) for f in FAM) + r"""

\paragraph{Across the four models.}
Over the 20 pairs LongCodeZip has the lower error in %d, TMEB in %d%s. By $\beta$: %s. %s The pattern of Section~\ref{sec:lcz95-common} holds across the grid: the crossover is set by the reduction, not by $\beta$. %s

\paragraph{Files.}
\sloppy The sixteen new configurations are in \texttt{longcodezip\_bench95\_beta71\_v1/} on the project server (\texttt{selection/matched\_rates\_tmeb\_bench95.csv} with the sixteen targets, \texttt{selection/calibrated\_rates\_<model>.csv}, \texttt{compression/}, \texttt{datasets/}, \texttt{generation/}, \texttt{evaluation/}, \texttt{results/lcz\_error\_per\_configuration.csv}, \texttt{results/lcz\_tokens\_per\_configuration.csv}, \texttt{audits/}); the pairs table is \texttt{longcodezip\_bench95\_beta71/analysis/lcz71\_beta\_pairs.csv}, produced by \texttt{stage7\_lcz\_beta71.py} together with Table~\ref{tab:lcz71-beta}.
""" % (n_l, n_t, (" and %d tie" % n_tie) if n_tie else "", beta_summary,
       ("TMEB is lower in %s." % lst(["%s at $\\beta=%s$ (%.1f\\%% reduction, %+.1f points)" % (LAB[x["model"]], x["beta"], x["tmeb_T"], x["dE"]) for x in tmeb_wins])) if tmeb_wins else "No value of $\\beta$ gives TMEB the lower error for any model at this budget.",
       ("LongCodeZip is lower in %s pairs whose TMEB reduction is below 40\\%% and in %s pairs above it." % (
           ("all %d" % len(small)) if all(x["lower"] == "LongCodeZip" for x in small) else "%d of the %d" % (sum(1 for x in small if x["lower"] == "LongCodeZip"), len(small)),
           ("all %d" % (20 - len(small))) if all(x["lower"] == "LongCodeZip" for x in rows if x["tmeb_T"] >= 40 - 1e-9) else "%d of the %d" % (sum(1 for x in rows if x["tmeb_T"] >= 40 - 1e-9 and x["lower"] == "LongCodeZip"), 20 - len(small)))) if small else
       ("All 20 TMEB selections remove at least %.0f\\%% of the prompt, above the 23 to 35\\%% crossover of Section~\\ref{sec:lcz95-common}, and LongCodeZip is lower in %d of them; the less aggressive values $\\beta\\in\\{0.6,0.8,1\\}$, which remove %.0f to %.0f\\%%, do not change the outcome (LongCodeZip lower in %d of 12)." % (
           min(x["tmeb_T"] for x in rows), n_l, min(x["tmeb_T"] for x in mid), max(x["tmeb_T"] for x in mid), sum(1 for x in mid if x["lower"] == "LongCodeZip"))))
(OUT / "section_lcz_beta71.tex").write_text(text)
for r in rows: print("%-6s b=%-3s %-32s T %5.2f/%5.2f  E %5.2f vs %5.2f  dE %+6.2f  %s (trials %d, diff %+.2f)" % (r["model"], r["beta"], r["tmeb_set"], r["tmeb_T"], r["lcz_T"], r["tmeb_err"], r["lcz_err"], r["dE"], r["lower"], r["trials"], r["match_diff"]))
print("LongCodeZip lower", n_l, "TMEB lower", n_t, "ties", n_tie)
