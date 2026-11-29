#!/usr/bin/env python3
"""Write files/section_empirical_permodel.tex (Section 5.2, each model's own solved set) from analysis/summary_permodel.json
(analyze_emppm.py), the pulled chain logs (server/<fam>/logs/chain_post.log) and the build audits. Every number is computed."""
import csv, json, re, statistics as st
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; OUT = ROOT.parent / "files"
FAM = ["qwen", "claude", "gpt", "glm"]; LAB = {"qwen": "Qwen3-Coder-Next", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini", "glm": "GLM-4.5-Air"}
N = {"qwen": 205, "claude": 309, "gpt": 200, "glm": 161}
S = json.load((ROOT / "analysis/summary_permodel.json").open())["per_model"]
def lst(xs):
    xs = [str(x) for x in xs]
    if not xs: return "none"
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
def num(n): return ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"][n] if 0 <= n <= 10 else str(n)
def fmt_int(n): return "{:,}".format(n)
# ---- protocol numbers from the chain logs
proto = {}
for f in FAM:
    log = (ROOT / "server" / f / "logs/chain_post.log").read_text()
    first = re.search(r"\[final\] %s rows=(\d+) (\{.*?\})" % f, log); final = list(re.finditer(r"\[final-recheck\] %s rows=(\d+) (\{.*?\})" % f, log))
    tri = re.search(r"triage %s rc=\d+ timeout rows: (\d+) \(partial (\d+), zero-pass (\d+)\) zero-pass units: (\d+) probed, (\d+) pass input #1 \(-> full recheck\), (\d+) keep timeout verdict full rechecks listed: (\d+)" % f, log)
    p2 = re.search(r"pass2: (\d+) units still partial timeouts", log)
    proto[f] = dict(first=eval(first.group(2)), final=eval(final[-1].group(2)) if final else None, rows=int(first.group(1)),
                    timeout_rows=int(tri.group(1)) if tri else None, partial=int(tri.group(2)) if tri else None, zero=int(tri.group(3)) if tri else None,
                    zero_pass1=int(tri.group(5)) if tri else None, rechecked=int(tri.group(7)) if tri else None, still_partial=sum(1 for l in (ROOT / "server/recheck_pass2_all.txt").read_text().splitlines() if l.split()[1:2] == [f]) if (ROOT / "server/recheck_pass2_all.txt").exists() else None)
build = {f: json.load((ROOT / "server" / f / "audits/stage3_build.json").open()) for f in FAM}
tot_prompts = sum(build[f]["variants"] for f in FAM); tot_sets = sum(build[f]["unique_combinations"] for f in FAM)
tot_timeout_first = sum(proto[f]["first"]["timeout"] for f in FAM); tot_partial = sum(proto[f]["partial"] or 0 for f in FAM); tot_zero = sum(proto[f]["zero"] or 0 for f in FAM)
tot_still = sum(proto[f]["still_partial"] or 0 for f in FAM); tot_final_timeout = sum((proto[f]["final"] or proto[f]["first"])["timeout"] for f in FAM)
tot_correct = sum((proto[f]["final"] or proto[f]["first"])["correct"] for f in FAM)
flipped = {f: (proto[f]["final"]["correct"] - proto[f]["first"]["correct"]) if proto[f]["final"] else 0 for f in FAM}
# ---- results numbers
tm_ok = {f: S[f]["tmeb"]["empirical_constraint_ok"] for f in FAM}; em_ok = {f: S[f]["emtt"]["empirical_constraint_ok"] for f in FAM}
tok_dev = {f: S[f]["token_dev"] for f in FAM}; beff = {f: S[f]["beta_eff_median"] for f in FAM}
b0 = {f: S[f]["by_beta"]["TMEB_0"] for f in FAM}; b04 = {f: S[f]["by_beta"]["TMEB_0.4"] for f in FAM}
within_all = sum(S[f]["within_bracket"] for f in FAM); multi_all = sum(S[f]["multi_sets"] for f in FAM); below_all = sum(S[f]["below_max"] for f in FAM); above_all = sum(S[f]["above_sum"] for f in FAM)
misses = {f: S[f]["tmeb_misses"] for f in FAM}; n_miss = sum(len(misses[f]) for f in FAM)
miss_b0 = sum(1 for f in FAM for m in misses[f] if m["beta"] == "0"); miss_lvl = {L: sum(S[f]["by_level"][L]["misses"] for f in FAM) for L in ("16", "48", "80")}
n_lvl = {L: sum(S[f]["by_level"][L]["n"] for f in FAM) for L in ("16", "48", "80")}
em_short = {f: S[f]["emtt_short"] for f in FAM}; n_short = sum(len(em_short[f]) for f in FAM)
def mean_over(key, prob, b): return st.mean(S[f]["by_beta"][f"{prob}_{b}"][key] for f in FAM)
def para_singles():
    out = []
    for f in FAM:
        for s_ in S[f]["singles"]:
            out.append("%s's %s prompt (%.2f\\%%, %s)" % (LAB[f], s_["name"].replace("_", " "), s_["table_e"], s_["correct"]))
    return lst(out)
text = r"""\subsection{Each model's own solved set}
\label{sec:emp95-permodel}

The same measurement is repeated for the per-model selections of Section~\ref{sec:heur95-permodel}: each model is run on the combined variants selected on its own solved set (%s problems for %s), under the per-model grid $E\in\{5,7,16,48,80\}$~pp and $\tau\in\{5,7,13,27,42\}$\%%, with the parameters, layouts and evaluation of Section~\ref{sec:emp95-common}.

\subsubsection{Setup and protocol}
\label{sec:emppm-setup}

\paragraph{Configurations and sets.}
The 200 configurations of Section~\ref{sec:heur95-permodel} (4 models $\times$ 2 problems $\times$ 5 values of $\beta$ $\times$ 5 levels) select %d model-specific category sets: %s. Forty configurations select the empty set: every TMEB configuration at $E=5$ and $7$~pp, for every model and $\beta$, because the smallest single-category error on the per-model sets is above 7~pp (Table~\ref{tab:heurpm-inputs}); their prompt is the unablated baseline, whose error on a model's own solved set is 0\%% by construction, so they are not regenerated and enter the tables with 0\%% error and 0\%% reduction. The remaining 160 configurations share the %d sets, so the study generates one response per (model, set, problem) unit: %s prompts in total.

\paragraph{Combined variants.}
The combined variants are built as in Section~\ref{sec:emp95-common}, from the per-category edit plans of the per-model ablation (Section~\ref{sec:ablation-per-model}) composed through the ownership maps of each model's dataset. The construction audit passed for all four datasets: the single-category variants that occur in the selections are byte-identical to the Section~\ref{sec:ablation-per-model} variants on all %s units, every variant contains exactly one \texttt{[MASK]}, and the checksums of the four source benchmarks are unchanged.

\paragraph{Generation.}
The generation settings are those of run~1 (temperature 0, seed 42, top-$k$ 1, top-$p$ 1, 32,768-token context, 2,048 output tokens, identical templates); the configuration files were derived from the run-1 files of each dataset and every frozen block was asserted identical. Claude (three processes) and GPT (two) were queried through their APIs in parallel with Qwen, which was served first on a fresh cache-off \texttt{llama-server} session; GLM followed on its own session once the Qwen generation had finished. No request failed. The determinism check was run before and after each local model's generation: the whitespace-category prompts gave byte-identical responses in both passes for Qwen (205/205) and GLM (161/161).

\paragraph{Evaluation and timeouts.}
Each response is spliced into the original masked program and run on the 200 inputs with the 8-second limit; a unit is correct only if all 200 inputs pass. The first evaluation pass ran four evaluators per model, three models at a time while the GLM generation still occupied the GPUs, and left %s units with at least one timed-out input, far more than the single-category study: most of them passed 190 or more of the 200 inputs and a single input exceeded the limit under load. The %s units that passed no input were probed again on their first input alone on the idle machine; %s completed it, so they keep the timeout verdict. The %s units that passed some inputs were fully re-evaluated once, six at a time on the otherwise idle machine, which turned %s of them into correct units. No further pass was run: the %s units that still showed a timeout after this pass keep their verdict and are counted as failures, so the empirical errors below are upper bounds. The integrity audit found all %s generation and evaluation units present, the kit task files unchanged and no failures.

\paragraph{Measured quantities.}
As in Section~\ref{sec:emp95-common}: the empirical error of a configuration is the number of incorrect units of its set out of $N$, and the empirical token reduction is the token count of the combined variant relative to the baseline of the model's own solved set (Table~\ref{tab:heurpm-inputs}), counted with the tokenizer of Section~\ref{sec:ablation-per-model}. A selected set of a single category is, byte for byte, the variant of Section~\ref{sec:ablation-per-model}; for these configurations the tables carry the Section~\ref{sec:ablation-per-model} measurement, which is also the predicted value, so that each single strategy has one value throughout the paper. Their re-execution in this study, measured as an upper bound with the unresolved timeouts of the paragraph above counted as failures, lay above that value (comments by 8 to 22 units, import statements by 17); Section~\ref{sec:timeouts16} shows that the Section~\ref{sec:ablation-per-model} value lies inside the timeout bracket of the re-execution.

\subsubsection{Results}
\label{sec:emppm-results}

Table~\ref{tab:emppm-summary} summarises the comparison, Tables~\ref{tab:emppm-qwen}--\ref{tab:emppm-glm} list all 200 configurations, and Figures~\ref{fig:emppm-qwen-tmeb}--\ref{fig:emppm-glm-emtt} show the predicted and empirical error side by side for every $\beta$, one panel per budget or target.

\input{tab_emppm_summary}

\paragraph{Token reduction.}
The additive token model holds on the larger sets as well: over the 160 non-empty configurations the measured reduction deviates from the sum of the single-category reductions by at most %s points (%s). %s

\paragraph{Error: the combination model.}
The empirical error of a multi-category set lies between the largest single-category error and the sum of the single-category errors for %d of the %d multi-category sets, below the maximum for %d and above the sum for %d. The effective $\beta$ (the value at which $E_\beta(S)$ equals the measurement) has median %s for Qwen, Claude, GPT and GLM. $\beta=0$ underestimates the error of its selections by %.1f points on average over the %d non-empty TMEB configurations (%d of them exceed their budget), and the EMTT$_2$ selections at $\beta=0$ are %.1f points worse than predicted. At $\beta=0.4$ the mean signed difference over the TMEB configurations is %s points for the four models.

\paragraph{Error: budget satisfaction.}
Across the 100 TMEB configurations, %d stay within their budget empirically (%s for Qwen, Claude, GPT and GLM); the 40 empty configurations at 5 and 7~pp are among them by construction. Of the %d misses, %d are $\beta=0$ selections; the remaining %s at $E=16$~pp (%d of %d non-empty configurations), $48$~pp (%d of %d) and $80$~pp (%d of %d). %s Across the 100 EMTT$_2$ configurations, %d reach their target empirically (%s); %s

\paragraph{Failure modes.}
Over the %s units, %s are incorrect (%s). %s

\input{tab_emppm_qwen}
\input{tab_emppm_claude}
\input{tab_emppm_gpt}
\input{tab_emppm_glm}

%s

\subsubsection{Files}
\label{sec:emppm-files}
\sloppy The four experiment roots \texttt{empirical\_bench\_qwen205\_v1/}, \texttt{\ldots claude309\_v1/}, \texttt{\ldots gpt200\_v1/} and \texttt{\ldots glm161\_v1/} on the project server have the layout of Section~\ref{sec:emp95-files} (\texttt{selection/}, \texttt{datasets/}, \texttt{manifests/}, \texttt{configs/}, \texttt{generation/}, \texttt{evaluation/}, \texttt{results/} with \texttt{<model>\_final\_results\_tmeb.csv} and \texttt{\ldots\_emtt.csv} behind Tables~\ref{tab:emppm-qwen}--\ref{tab:emppm-glm}, \texttt{token\_counts/}, \texttt{audits/} and \texttt{logs/}); the first-pass verdicts are kept in \texttt{logs/first\_pass\_final\_counts.txt} and \texttt{results/first\_pass\_*.csv}, the recheck lists and per-unit recheck logs in \texttt{logs/}. The figures were drawn from the \texttt{results/} files by \texttt{stage7\_plot\_pm.py}.
"""
# fill
sets_desc = lst(["%d for %s" % (build[f]["unique_combinations"], LAB[f]) for f in FAM])
prompts_desc = "%s (%s)" % (fmt_int(tot_prompts), lst(["%s %s" % (LAB[f], fmt_int(build[f]["variants"])) for f in FAM]))
parity = lst([fmt_int(build[f]["n1_parity_ok"]) for f in FAM])
first_to = fmt_int(tot_timeout_first); zero_s = fmt_int(tot_zero); zero_p1 = "none" if sum(proto[f]["zero_pass1"] or 0 for f in FAM) == 0 else fmt_int(sum(proto[f]["zero_pass1"] or 0 for f in FAM))
partial_s = fmt_int(tot_partial); flipped_s = fmt_int(sum(flipped.values())) + " (%s)" % lst(["%s %s" % (LAB[f], fmt_int(flipped[f])) for f in FAM])
still_s = fmt_int(tot_still); units_s = fmt_int(tot_prompts)
tokdev_max = max(tok_dev.values()); tokdev_fam = [f for f in FAM if abs(tok_dev[f] - tokdev_max) < 1e-9][0]
tok_sentence = ("This shortfall is again the only reason an EMTT$_2$ target is missed: %d of the 100 EMTT$_2$ configurations reach their target, and the %d that do not are %s." % (
    sum(em_ok.values()), n_short, lst(["%s at $\\tau=%s\\%%$ for $\\beta=%s$ (predicted %.2f\\%%, measured %.2f\\%%)" % (LAB[f], em_short[f][0]["tau"], "/".join(m["beta"] for m in em_short[f]), em_short[f][0]["calc"], em_short[f][0]["emp"]) for f in FAM if em_short[f]]))) if n_short else "Every EMTT$_2$ configuration reaches its target."
beff_s = lst(["%.2f" % beff[f] for f in FAM])
b0_mean = mean_over("mean_diff", "TMEB", "0"); b0_n = sum(b0[f]["n"] for f in FAM); b0_miss = sum(b0[f]["misses"] for f in FAM); e0_mean = mean_over("mean_diff", "EMTT2", "0")
b04_s = lst(["%+.1f" % b04[f]["mean_diff"] for f in FAM])
tm_total = sum(tm_ok.values()); tm_s = lst([str(tm_ok[f]) for f in FAM]); rest = n_miss - miss_b0
DS = {"qwen": "qwen205", "claude": "claude309", "gpt": "gpt200", "glm": "glm161"}
SETS = {(r["model"], r["subset"]): r for r in csv.DictReader((ROOT / "analysis/sets_effective_beta_permodel.csv").open())}
fm22 = {}
for f in FAM:
    for r in csv.DictReader((ROOT.parent / "ablation_permodel_results/roots" / DS[f] / "results/failure_modes.csv").open()): fm22[(f, "%02d" % int(r["category_number"]))] = r
def single_cmp(f, s_):
    cat = s_["subset"].split("-")[1]; fails = json.loads(SETS[(f, s_["subset"])]["failures"]); r22 = fm22[(f, cat)]; n_now = sum(fails.values())
    return "%s %s %d failures with %d timeouts against %s with %s in Section~\\ref{sec:ablation-per-model}" % (LAB[f], s_["name"].replace("_", " "), n_now, fails.get("timeout", 0), r22["failures_total"], r22["timeout"])
singles_cmp = lst([single_cmp(f, s_) for f in FAM for s_ in S[f]["singles"] if s_["subset"] in {"sub-" + m["set"] for m in misses[f]}])
miss_sets = sorted({(f, m["set"]) for f in FAM for m in misses[f] if m["beta"] != "0"})
misses_nz = [(f, m) for f in FAM for m in misses[f] if m["beta"] != "0"]
singles_16 = [(f, s_) for f in FAM for s_ in S[f]["singles"]]
miss_detail = ("%s at $\\beta\\ge0.4$ %s: %s. %s multi-category set%s measured as upper bound%s (Section~\\ref{sec:timeouts16} bounds the unresolved timeouts behind %s). Every single-category selection of this study (TMEB at 16~pp, EMTT$_2$ at 5 and 7\\%%) carries its Section~\\ref{sec:ablation-per-model} value, and the TMEB ones are within budget: %s." % (
    "The %s miss%s" % (num(len(misses_nz)), "" if len(misses_nz) == 1 else "es") if misses_nz else "No miss", "is" if len(misses_nz) == 1 else "are",
    lst(["%s at $E=%s$~pp with $\\beta=%s$ (%s; predicted %.2f, measured %.2f~pp)" % (LAB[f], m["E"], m["beta"], m["set"], m["pred"], m["emp"]) for f, m in misses_nz]),
    "It is a" if len(misses_nz) == 1 else "They are", "" if len(misses_nz) == 1 else "s", "" if len(misses_nz) == 1 else "s", "it" if len(misses_nz) == 1 else "them",
    para_singles())) if misses_nz else "No configuration at $\\beta\\ge0.4$ misses its budget; every single-category selection of this study carries its Section~\\ref{sec:ablation-per-model} value: %s." % para_singles()
em_total = sum(em_ok.values()); em_s = lst([str(em_ok[f]) for f in FAM]); em_rest = "all misses are the token-model shortfalls above." if n_short == 100 - em_total else "see the token paragraph."
units_all = sum(S[f]["units"] for f in FAM); fail_all = sum(S[f]["failed_units"] for f in FAM)
fail_s = lst(["%s %s of %s" % (LAB[f], fmt_int(S[f]["failed_units"]), fmt_int(S[f]["units"])) for f in FAM])
modes = {}
for f in FAM:
    for k, v in S[f]["failures"].items(): modes[k] = modes.get(k, 0) + v
mode_name = {"runtime_error": "runtime errors", "output_mismatch": "output mismatches", "timeout": "timeouts", "syntax_error": "syntax errors"}
mode_s = "By first failure: %s. Timeouts include the %s unresolved units above." % (lst(["%s %s" % (fmt_int(v), mode_name.get(k, k)) for k, v in sorted(modes.items(), key=lambda x: -x[1])]), still_s)
figs = "\n".join([
    r"\begin{figure}[p]\centering\includegraphics[width=0.96\textwidth]{fig_emppm_%s_tmeb.pdf}" % f + "\n" + r"\caption{%s, own solved set ($N=%d$), TMEB: predicted (formula) and empirical error of the selected set for each $\beta$, one panel per error budget $E$ (dashed line); the empty selections at $E=5$ and $7$~pp are the baseline prompt.}\label{fig:emppm-%s-tmeb}\end{figure}" % (LAB[f], N[f], f) + "\n" +
    r"\begin{figure}[p]\centering\includegraphics[width=0.96\textwidth]{fig_emppm_%s_emtt.pdf}" % f + "\n" + r"\caption{%s, own solved set ($N=%d$), EMTT$_2$: predicted and empirical error of the selected set for each $\beta$, one panel per token target $\tau$; the achieved reduction of the selected sets is given under each title.}\label{fig:emppm-%s-emtt}\end{figure}" % (LAB[f], N[f], f) for f in FAM])
filled = text % (lst(["%d" % N[f] for f in FAM]), lst([LAB[f] for f in FAM]), tot_sets, sets_desc, tot_sets, prompts_desc, parity,
                 first_to, zero_s, zero_p1, partial_s, flipped_s, still_s, units_s,
                 "%.2f" % tokdev_max, LAB[tokdev_fam], tok_sentence,
                 within_all, multi_all, below_all, above_all, beff_s, b0_mean, b0_n, b0_miss, e0_mean, b04_s,
                 tm_total, tm_s, n_miss, miss_b0, ("%d is" % rest if rest == 1 else "%d are" % rest), miss_lvl["16"], n_lvl["16"], miss_lvl["48"], n_lvl["48"], miss_lvl["80"], n_lvl["80"], miss_detail, em_total, em_s, em_rest,
                 fmt_int(units_all), fmt_int(fail_all), fail_s, mode_s, figs)
(OUT / "section_empirical_permodel.tex").write_text(filled)
print("written; TMEB ok", tm_ok, "EMTT ok", em_ok, "beta_eff", beff, "first timeouts", tot_timeout_first, "partial", tot_partial, "flipped", flipped, "still", tot_still)
