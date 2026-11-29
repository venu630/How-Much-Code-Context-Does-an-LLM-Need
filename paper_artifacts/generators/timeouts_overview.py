#!/usr/bin/env python3
"""Execution timeouts in the two empirical studies (Sections 5.1 and 5.2), study-wide and within the TMEB selections.
Inputs: timeouts_summary/server/results/units_{common95,permodel}.csv (one row per evaluated unit, extracted on the server by
extract_units.py from the finished roots), empirical_permodel/server/recheck_pass2_all.txt (the 951 unresolved units),
empirical_{bench95,permodel}/server/.../empirical_error_per_configuration.csv (the 120 + 100 TMEB configurations and their sets),
ablation_reps_results/per_run_category_counts.csv and ablation_permodel_results/combined/per_model_category_summary.csv
(timeout counts of the single-category variants, whose values the singleton selections carry).
Writes analysis/timeouts_overview.{json,csv}, files/tab_timeouts_overview.tex, files/tab_timeouts_configs.tex, files/section_timeouts_overview.tex."""
import csv, json, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; P = ROOT.parent; FILES = P / "files"; OUT = ROOT / "analysis"; OUT.mkdir(exist_ok=True)
FAM = ["qwen", "claude", "gpt", "glm"]
NAME = {"qwen": "Qwen3-Coder-Next", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini", "glm": "GLM-4.5-Air"}
NPM = {"qwen": 205, "claude": 309, "gpt": 200, "glm": 161}
def load(f): return list(csv.DictReader(open(f)))
# ---------------- units
U = load(ROOT / "server/results/units_common95.csv"); V = load(ROOT / "server/results/units_permodel.csv")
p2 = set()
for l in open(P / "empirical_permodel/server/recheck_pass2_all.txt"):
    p = l.split(); p2.add((p[-3], p[-2], p[-1]))
for r in V: r["pass2_list"] = "1" if (r["fam"], r["subset"], r["task"]) in p2 else "0"
for r in U + V:
    for k in ("zero_pass", "pass1", "pass2_list", "pass2_run", "correct"): r[k] = int(r[k])
    r["failed"] = 1 - r["correct"]
def unresolved(r, study):
    # per-model: still timing out after the single recheck pass; common: not reached by the serial pass 2 (keeps the pass-1 timeout verdict)
    return r["final_class"] == "timeout" and r["pass1"] == 1 and (r["pass2_run"] == 0 if study == "common95" else True)
def tally(rows, study):
    t = collections.OrderedDict()
    t["units"] = len(rows); t["failures"] = sum(r["failed"] for r in rows); t["final_timeouts"] = sum(r["final_class"] == "timeout" for r in rows)
    t["first_input"] = sum(r["zero_pass"] for r in rows)
    fi = [r for r in rows if r["zero_pass"]]
    t["first_input_probe_timeout"] = sum("timeout" in r["probe_outcomes"] for r in fi)
    t["first_input_probe_crash_or_mismatch"] = len(fi) - t["first_input_probe_timeout"]
    t["partial_rechecked"] = sum(r["pass1"] for r in rows)
    pr = [r for r in rows if r["pass1"]]
    t["partial_resolved_correct"] = sum(r["final_class"] == "correct" for r in pr)
    t["partial_resolved_other_failure"] = sum(r["final_class"] in ("output_mismatch", "runtime_error", "syntax_error") for r in pr)
    if study == "common95":
        t["partial_timeout_after_pass1"] = sum(r["pass2_list"] for r in rows)
        p2r = [r for r in rows if r["pass2_run"]]
        t["pass2_run"] = len(p2r); t["pass2_correct"] = sum(r["final_class"] == "correct" for r in p2r)
        t["pass2_other_failure"] = sum(r["final_class"] in ("output_mismatch", "runtime_error") for r in p2r)
        t["pass2_timeout_again"] = sum(r["final_class"] == "timeout" for r in p2r)
    t["unresolved"] = sum(unresolved(r, study) for r in rows)
    t["unresolved_share_of_failures_pct"] = round(100 * t["unresolved"] / t["failures"], 2) if t["failures"] else 0.0
    t["unresolved_share_of_timeouts_pct"] = round(100 * t["unresolved"] / t["final_timeouts"], 2) if t["final_timeouts"] else 0.0
    return t
# ---------------- configurations
def cfgs(study):
    out = {}
    if study == "common95":
        rows = load(P / "empirical_bench95/server/results/empirical_error_per_configuration.csv")
        for f in FAM: out[f] = [r for r in rows if r["Model"] == f and r["Problem"] == "TMEB"]
    else:
        for f in FAM: out[f] = [r for r in load(P / f"empirical_permodel/server/{f}/results/empirical_error_per_configuration.csv") if r["Problem"] == "TMEB"]
    return out
# ablation-run timeout counts for the singleton sets
abl_common = collections.defaultdict(list)
for r in load(P / "ablation_reps_results/per_run_category_counts.csv"): abl_common[(r["model_family"], r["ablation_variant"][:2], r["run"])] = r
BASIS = {"qwen": ["01"], "glm": ["02"], "claude": ["%02d" % i for i in range(1, 11)], "gpt": ["%02d" % i for i in range(1, 11)]}
def abl_common_counts(f, cat):
    rs = [abl_common[(f, cat, run)] for run in BASIS[f]]
    return dict(N=95, failures=sum(95 - int(r["correct"]) for r in rs) / len(rs), timeouts=sum(int(r["timeout"]) for r in rs) / len(rs), runs=len(rs))
abl_pm = {}
for r in load(P / "ablation_permodel_results/combined/per_model_category_summary.csv"):
    if r["model_family"] in FAM: abl_pm[(r["model_family"], "%02d" % int(r["category_number"]))] = dict(N=int(r["tasks"]), failures=int(r["tasks"]) - int(r["correct"]), timeouts=int(r["mode_timeout"]), runs=1)
RES = collections.OrderedDict()
for study, rows, N in (("common95", U, {f: 95 for f in FAM}), ("permodel", V, NPM)):
    S = collections.OrderedDict(); S["all"] = collections.OrderedDict(); S["tmeb_sets"] = collections.OrderedDict(); S["configs"] = collections.OrderedDict()
    C = cfgs(study)
    for f in FAM + ["total"]:
        fr = rows if f == "total" else [r for r in rows if r["fam"] == f]
        S["all"][f] = tally(fr, study)
        fams = FAM if f == "total" else [f]
        sel = {(g, r["Subset"]) for g in fams for r in C[g] if r["Source"] == "re-executed" and r["Subset"] != "(empty)"}
        tr = [r for r in fr if (r["fam"], r["subset"]) in sel]
        t = tally(tr, study); t["distinct_sets"] = len(sel)
        # singleton sets carry the ablation-run measurement (one value per strategy throughout the paper); their timeouts come from that run
        sing = {(g, r["Subset"]) for g in fams for r in C[g] if r["Source"] == "ablation run"}
        t["singleton_sets"] = len(sing); sf = st = 0.0; su = 0
        for g, s in sing:
            a = abl_common_counts(g, s[4:6]) if study == "common95" else abl_pm[(g, s[4:6])]
            sf += a["failures"]; st += a["timeouts"]; su += a["N"]
        t["singleton_units"] = su; t["singleton_failures"] = round(sf, 1); t["singleton_timeouts"] = round(st, 1)
        t["empty_sets"] = len({(g, r["Subset"]) for g in fams for r in C[g] if r["Subset"] == "(empty)"})
        S["tmeb_sets"][f] = t
        # configuration-level: within budget under the upper bound (reported) and under the lower bound (unresolved units counted as correct)
        cf = collections.OrderedDict(n=0, re_executed=0, singleton=0, empty=0, within_upper=0, within_lower=0, flips=[], misses_lower=[], failures_weighted=0.0, unresolved_weighted=0)
        for g in fams:
            for r in C[g]:
                cf["n"] += 1; lvl = float(r["Level"]); n = N[g]; e_up = float(r["Empirical error (pp)"])
                if r["Subset"] == "(empty)": cf["empty"] += 1; nf = 0; nu = 0
                elif r["Source"] == "ablation run":
                    cf["singleton"] += 1; a = abl_common_counts(g, r["Subset"][4:6]) if study == "common95" else abl_pm[(g, r["Subset"][4:6])]; nf = a["failures"]; nu = 0
                else:
                    cf["re_executed"] += 1; ur = [x for x in fr if x["fam"] == g and x["subset"] == r["Subset"]]
                    nf = sum(x["failed"] for x in ur); nu = sum(unresolved(x, study) for x in ur)
                    assert abs(nf / n * 100 - e_up) < 0.01, (study, g, r["Subset"], nf, e_up)
                cf["failures_weighted"] += nf; cf["unresolved_weighted"] += nu
                e_lo = (nf - nu) / n * 100
                wu = e_up <= lvl + 1e-9; wl = e_lo <= lvl + 1e-9
                cf["within_upper"] += wu; cf["within_lower"] += wl
                if wl and not wu: cf["flips"].append(dict(model=g, beta=r["beta"], level=r["Level"], set=r["Names"], upper=round(e_up, 2), lower=round(e_lo, 2), unresolved=nu, failures=nf))
                if not wl: cf["misses_lower"].append(dict(model=g, beta=r["beta"], level=r["Level"], set=r["Names"], upper=round(e_up, 2), lower=round(e_lo, 2), unresolved=nu))
        cf["unresolved_share_weighted_pct"] = round(100 * cf["unresolved_weighted"] / cf["failures_weighted"], 2) if cf["failures_weighted"] else 0.0
        S["configs"][f] = cf
    RES[study] = S
json.dump(RES, open(OUT / "timeouts_overview.json", "w"), indent=1)
with open(OUT / "timeouts_overview.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["study", "scope", "model", "key", "value"])
    for study in RES:
        for scope in ("all", "tmeb_sets"):
            for f in RES[study][scope]:
                for k, v in RES[study][scope][f].items(): w.writerow([study, scope, f, k, v])
# ---------------- tables
def n(x): return f"{x:,}" if isinstance(x, int) else (f"{x:.1f}" if abs(x - round(x)) > 1e-9 else f"{int(round(x)):,}")
L = [r"\begin{table}[htbp]", r"\centering", r"\scriptsize", r"\setlength{\tabcolsep}{3pt}",
     r"\caption{Execution timeouts in the two empirical studies. Left: every evaluated unit of the study (all selected sets, TMEB and EMTT$_2$). Right: the units of the multi-category sets selected by at least one TMEB configuration, each unit counted once. ``First'' are first-input timeouts (units that passed no input under load and did not pass their first input when probed alone; kept as failures). ``Partial'' are units that passed some inputs before timing out and were re-evaluated in full. ``Unres.'' are the partial timeouts that still carried a timeout verdict when the re-evaluation ended (Section~\ref{sec:emp95-permodel}: after the single pass; Section~\ref{sec:emp95-common}: the units the serial second pass did not reach). ``Share'' is the unresolved units as a percentage of the measured failures in that scope.}",
     r"\label{tab:timeouts-overview}", r"\begin{tabular}{llrrrrrrrrrrr}", r"\toprule",
     r" & & \multicolumn{5}{c}{All evaluated units} & \multicolumn{6}{c}{Units of the re-executed TMEB sets} \\", r"\cmidrule(lr){3-7} \cmidrule(lr){8-13}",
     r"Study & Model & Units & Timeouts & First & Partial & Unres. & Sets & Units & Fail. & First & Unres. & Share (\%) \\", r"\midrule"]
for study, lab in (("common95", r"Sec.~\ref{sec:emp95-common} (common 95)"), ("permodel", r"Sec.~\ref{sec:emp95-permodel} (own sets)")):
    for i, f in enumerate(FAM + ["total"]):
        a = RES[study]["all"][f]; t = RES[study]["tmeb_sets"][f]
        L.append(f"{lab if i == 0 else ''} & {NAME.get(f, 'All four')} & {n(a['units'])} & {n(a['final_timeouts'])} & {n(a['first_input'])} & {n(a['partial_rechecked'])} & {n(a['unresolved'])} & {t['distinct_sets']} & {n(t['units'])} & {n(t['failures'])} & {n(t['first_input'])} & {n(t['unresolved'])} & {t['unresolved_share_of_failures_pct']:.1f} \\\\" + (r"[1pt]\midrule" if f == "total" and study == "common95" else ""))
L += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]
(FILES / "tab_timeouts_overview.tex").write_text("\n".join(L) + "\n")
L = [r"\begin{table}[htbp]", r"\centering", r"\scriptsize", r"\setlength{\tabcolsep}{3.5pt}",
     r"\caption{TMEB configurations and the unresolved timeouts. ``Re-exec.'' configurations select a multi-category set that was generated and evaluated in the study; ``single'' configurations select one category and carry the ablation-run value (Section~\ref{sec:emp95-common}, measured quantities); ``empty'' configurations select nothing. ``Upper'' counts the configurations within their error budget with the unresolved units as failures (the values reported in Sections~\ref{sec:emp95-common} and~\ref{sec:emp95-permodel}); ``lower'' counts them with the unresolved units as correct. ``Fail.'' and ``Unres.'' sum the failures and unresolved units over the configurations (a set selected by several configurations is counted each time); ``Share'' is their ratio.}",
     r"\label{tab:timeouts-configs}", r"\begin{tabular}{llrrrrrrrrr}", r"\toprule",
     r" & & & \multicolumn{3}{c}{Configurations by set} & \multicolumn{2}{c}{Within budget} & & & \\", r"\cmidrule(lr){4-6} \cmidrule(lr){7-8}",
     r"Study & Model & Configs & re-exec. & single & empty & upper & lower & Fail. & Unres. & Share (\%) \\", r"\midrule"]
for study, lab in (("common95", r"Sec.~\ref{sec:emp95-common} (common 95)"), ("permodel", r"Sec.~\ref{sec:emp95-permodel} (own sets)")):
    for i, f in enumerate(FAM + ["total"]):
        c = RES[study]["configs"][f]
        L.append(f"{lab if i == 0 else ''} & {NAME.get(f, 'All four')} & {c['n']} & {c['re_executed']} & {c['singleton']} & {c['empty']} & {c['within_upper']} & {c['within_lower']} & {n(c['failures_weighted'])} & {c['unresolved_weighted']} & {c['unresolved_share_weighted_pct']:.1f} \\\\" + (r"[1pt]\midrule" if f == "total" and study == "common95" else ""))
L += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]
(FILES / "tab_timeouts_configs.tex").write_text("\n".join(L) + "\n")
# ---------------- section text
A = RES["common95"]["all"]["total"]; B = RES["permodel"]["all"]["total"]; TA = RES["common95"]["tmeb_sets"]; TB = RES["permodel"]["tmeb_sets"]; CA = RES["common95"]["configs"]; CB = RES["permodel"]["configs"]
def lst(xs):
    xs = list(xs); return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
def bymodel(scope, key, fmt=n): return lst(f"{NAME[f]} {fmt(scope[f][key])}" for f in FAM)
def flips_text(cf):
    fl = cf["flips"]
    if not fl: return "none of them changes its budget verdict when the unresolved units are counted as correct"
    return f"{len(fl)} of them {'is' if len(fl) == 1 else 'are'} within budget only when the unresolved units are counted as correct: " + lst(f"{NAME[x['model']]} at $\\beta={x['beta']}$, {x['level']}~pp ({x['set'].replace('_', ' ').replace('+', ' + ')}; {x['upper']:.2f} against {x['lower']:.2f}~pp)" for x in fl)
def remaining_text(ca, cb):
    z = [x for x in ca["misses_lower"] if x["beta"] == "0"] + [x for x in cb["misses_lower"] if x["beta"] == "0"]
    nz_a = [x for x in ca["misses_lower"] if x["beta"] != "0"]; nz_b = [x for x in cb["misses_lower"] if x["beta"] != "0"]
    def one(x): return f"{NAME[x['model']]} at $\\beta={x['beta']}$, {x['level']}~pp ({x['set'].replace('_', ' ').replace('+', ' + ')}; lower bound {x['lower']:.2f}~pp with {str(x['unresolved']) + ' unresolved unit' + ('s' if x['unresolved'] != 1 else '') if x['unresolved'] else 'no unresolved unit'})"
    s = f"The other {len(ca['misses_lower']) + len(cb['misses_lower'])} exceedances of the two sections stand under the lower bound as well. Of these, {len(z)} are $\\beta=0$ selections, whose error the max-only model underestimates whatever the timeouts. "
    s += f"The remaining {len(nz_a) + len(nz_b)} are at $\\beta\\ge0.4$: on the common set {lst(one(x) for x in nz_a) if nz_a else 'none'}; on the own solved sets {lst(one(x) for x in nz_b) if nz_b else 'none'}. "
    s += "For each of them the definite failures alone exceed the budget, so these misses are properties of the error model and not of the measurement."
    return s
T = []
T.append(r"\section{Execution timeouts in the empirical evaluations}"); T.append(r"\label{sec:timeouts-all}"); T.append("")
T.append(rf"Section~\ref{{sec:timeouts16}} bounded the effect of the unresolved execution timeouts for the one tier where they decide a budget verdict, the $E=16$~pp budget of the per-model study. This section gives the complete account for both empirical studies, the common set of Section~\ref{{sec:emp95-common}} and the own solved sets of Section~\ref{{sec:emp95-permodel}}: how many completions were evaluated, how many timed out on their first input, how many partial timeouts were re-evaluated and how many of those remained unresolved, how the unresolved units are distributed over the models, and what share of the measured failures they are. The counts come from the stored per-unit evaluation records and recheck lists of the two studies; no model was called and no program was re-executed.")
T.append("")
T.append(r"\paragraph{Protocol recalled.}")
T.append(rf"A unit is one completion spliced into its masked program and run on the 200 kept inputs with the 8-second limit, six units in parallel. After this loaded first pass every unit with at least one timed-out input is triaged. Units that passed no input are probed once more on their first input alone; a unit that still does not pass it keeps its failure verdict (first-input timeout). Units that passed some inputs are re-evaluated in full once (pass 1). In the common-set study a serial second pass was started for the units that still timed out after pass 1 and stopped by decision after {A['pass2_run']} of {A['partial_timeout_after_pass1']} units; the per-model study had no second pass. A partial timeout is \emph{{unresolved}} when the last pass applied to it still ended with a timeout: in the per-model study these are the units that timed out again in pass 1, in the common-set study the units the second pass did not reach. Unresolved units are counted as failures in every error reported in this paper, so every affected error is an upper bound; a unit that timed out again when run alone in the serial pass is a definite failure under the protocol.")
T.append("")
T.append(r"\input{tab_timeouts_overview}"); T.append("")
T.append(r"\paragraph{All evaluated completions.}")
T.append(rf"Table~\ref{{tab:timeouts-overview}} (left) covers every unit of the two studies, TMEB and EMTT$_2$ sets alike. The common-set study evaluated {n(A['units'])} completions, of which {n(A['final_timeouts'])} carry a timeout verdict: {n(A['first_input'])} first-input timeouts and {n(A['partial_rechecked'])} partial timeouts sent to pass 1. Pass 1 turned {n(A['partial_resolved_correct'])} of the {n(A['partial_rechecked'])} into correct units and {n(A['partial_resolved_other_failure'])} into definite failures of another kind (wrong output or a runtime error once the run completed); {n(A['partial_timeout_after_pass1'])} timed out again. Of these, the serial second pass reached {A['pass2_run']}: {A['pass2_correct']} became correct, {A['pass2_other_failure']} failed definitely and {A['pass2_timeout_again']} timed out again with the machine otherwise idle. The remaining {n(A['unresolved'])} units were not reached and are the unresolved partial timeouts of this study. The per-model study evaluated {n(B['units'])} completions with {n(B['final_timeouts'])} timeout verdicts: {n(B['first_input'])} first-input timeouts and {n(B['partial_rechecked'])} partial timeouts, of which pass 1 resolved {n(B['partial_resolved_correct'])} as correct and {n(B['partial_resolved_other_failure'])} as definite failures, leaving {n(B['unresolved'])} unresolved. The probe of the first-input timeouts is informative in itself: when run alone on their first input, {n(A['first_input_probe_crash_or_mismatch'])} of the {n(A['first_input'])} common-set units and {n(B['first_input_probe_crash_or_mismatch'])} of the {n(B['first_input'])} per-model units crashed or printed a wrong answer rather than timing out, so most ``timeouts'' of the loaded pass that passed no input are programs that fail on their first input in any case.")
T.append("")
T.append(r"\paragraph{Within the TMEB selections.}")
T.append(rf"The right half of Table~\ref{{tab:timeouts-overview}} restricts the count to the multi-category sets that at least one TMEB configuration selects, with each unit counted once however many configurations select its set. Single-category selections are not in this count: by the rule of Section~\ref{{sec:emp95-common}} they carry the ablation-run measurement of Section~\ref{{sec:ablation95}} or~\ref{{sec:ablation-per-model}}, in which the timeouts were counted in the same way and no unit is unresolved ({TA['total']['singleton_sets']} singleton sets with {n(TA['total']['singleton_timeouts'])} timed-out units among {n(TA['total']['singleton_failures'])} failures in the common-set study, averaged over the ten runs for Claude Sonnet 4.6 and GPT-5.4-mini; {TB['total']['singleton_sets']} singleton sets with {n(TB['total']['singleton_timeouts'])} timed-out units among {n(TB['total']['singleton_failures'])} failures in the per-model study). The empty selections at the smallest budgets have no units. In the common-set study the {TA['total']['distinct_sets']} re-executed TMEB sets hold {n(TA['total']['units'])} units with {n(TA['total']['failures'])} failures; {n(TA['total']['first_input'])} of the failures are first-input timeouts and {n(TA['total']['unresolved'])} are unresolved partial timeouts, {TA['total']['unresolved_share_of_failures_pct']:.1f}\% of the failures. In the per-model study the {TB['total']['distinct_sets']} re-executed TMEB sets hold {n(TB['total']['units'])} units with {n(TB['total']['failures'])} failures, {n(TB['total']['first_input'])} first-input timeouts and {n(TB['total']['unresolved'])} unresolved partial timeouts, {TB['total']['unresolved_share_of_failures_pct']:.1f}\% of the failures.")
T.append("")
T.append(r"\paragraph{Distribution over the models.}")
SH = "unresolved_share_of_failures_pct"
def shares(scope): return lst(f"{scope[f][SH]:.1f}" for f in FAM)
T.append(rf"The unresolved units of the TMEB sets are distributed as follows. Common set: {bymodel(TA, 'unresolved')}, which is {shares(TA)}\% of each model's failures in those sets. Own solved sets: {bymodel(TB, 'unresolved')}, or {shares(TB)}\% of the failures. Over all units of the per-model study (both methods) the 951 unresolved units split {bymodel(RES['permodel']['all'], 'unresolved')}; Claude Sonnet 4.6 has the most because its solved set is the largest (309 problems) and its selected sets the most numerous. Across both studies the unresolved units are {n(A['unresolved'] + B['unresolved'])} of {n(A['units'] + B['units'])} evaluated completions ({100 * (A['unresolved'] + B['unresolved']) / (A['units'] + B['units']):.2f}\%) and {n(A['unresolved'] + B['unresolved'])} of {n(A['failures'] + B['failures'])} measured failures ({100 * (A['unresolved'] + B['unresolved']) / (A['failures'] + B['failures']):.1f}\%).")
T.append("")
T.append(r"\input{tab_timeouts_configs}"); T.append("")
T.append(r"\paragraph{Effect on the budget verdicts.}")
T.append(rf"Table~\ref{{tab:timeouts-configs}} counts the TMEB configurations rather than the units, so a set selected at several $\beta$ values or budgets is counted each time, as in the within-budget counts of Sections~\ref{{sec:emp95-common}} and~\ref{{sec:emp95-permodel}}. Weighted in this way the unresolved units are {CA['total']['unresolved_share_weighted_pct']:.1f}\% of the failures behind the {CA['total']['n']} common-set configurations and {CB['total']['unresolved_share_weighted_pct']:.1f}\% of the failures behind the {CB['total']['n']} per-model configurations. Counting every unresolved unit as correct instead of as a failure moves the within-budget count from {CA['total']['within_upper']} to {CA['total']['within_lower']} of {CA['total']['n']} on the common set and from {CB['total']['within_upper']} to {CB['total']['within_lower']} of {CB['total']['n']} on the own solved sets. On the common set {flips_text(CA['total'])}. On the own solved sets {flips_text(CB['total'])}. {remaining_text(CA['total'], CB['total'])}")
T.append("")
T.append(r"\paragraph{Files.}")
T.append(r"The per-unit records were extracted from the \texttt{results.jsonl} files of each selected set and the recheck lists of the two studies (\texttt{logs/timeout\_triage/probe\_report.jsonl}, \texttt{logs/recheck\_pass1.txt}, \texttt{logs/recheck\_pass2.txt} and the per-unit \texttt{recheck2\_*.log} files of the common-set root; the same files and \texttt{recheck\_pass2\_all.txt} for the per-model roots) by \texttt{extract\_units.py} into \texttt{units\_common95.csv} and \texttt{units\_permodel.csv} under \texttt{timeouts\_summary\_v1/results/}. The script \texttt{timeouts\_overview.py} joins them with the configuration tables of Sections~\ref{sec:emp95-common} and~\ref{sec:emp95-permodel} and the ablation-run timeout counts, and writes \texttt{timeouts\_overview.json}, Table~\ref{tab:timeouts-overview} and Table~\ref{tab:timeouts-configs}.")
(FILES / "section_timeouts_overview.tex").write_text("\n".join(T) + "\n")
print(json.dumps({s: {sc: {f: {k: v for k, v in RES[s][sc][f].items() if k != "flips"} for f in RES[s][sc]} for sc in RES[s]} for s in RES}["common95"]["all"]["total"], indent=0))
for s in RES:
    print(s, "ALL total", {k: RES[s]["all"]["total"][k] for k in ("units", "failures", "final_timeouts", "first_input", "partial_rechecked", "unresolved", "unresolved_share_of_failures_pct")})
    print(s, "TMEB sets total", RES[s]["tmeb_sets"]["total"])
    print(s, "configs total", RES[s]["configs"]["total"])
    for f in FAM: print("  ", f, "unres all", RES[s]["all"][f]["unresolved"], "tmeb", RES[s]["tmeb_sets"][f]["unresolved"], "share", RES[s]["tmeb_sets"][f]["unresolved_share_of_failures_pct"], "cfg", RES[s]["configs"][f]["within_upper"], RES[s]["configs"][f]["within_lower"], RES[s]["configs"][f]["flips"])
