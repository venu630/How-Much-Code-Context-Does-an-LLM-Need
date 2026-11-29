#!/usr/bin/env python3
"""Quantifies the unresolved timeouts behind the TMEB exceedances at E=16 pp on each model's own solved set (Section 5.2).
Inputs: empirical_permodel/server/<fam>/results/empirical_error_per_{configuration,subset}.csv, server/recheck_pass2_all.txt
(the 951 units that still showed a partial timeout after recheck pass 1), heuristics_permodel/server/inputs/<fam>_strategy_inputs.csv
and ablation_permodel_results/combined/per_model_category_summary.csv (Section 2.2 reference values).
Writes analysis/timeout_bounds_e16.csv, analysis/timeout_bounds_e16.json and files/tab_timeout_bounds_e16.tex."""
import csv, json, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; P = ROOT.parent; OUT = ROOT / "analysis"; FILES = P / "files"
FAM = ["qwen", "claude", "gpt", "glm"]; N = {"qwen": 205, "claude": 309, "gpt": 200, "glm": 161}
NAME = {"qwen": "Qwen3-Coder-Next", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini", "glm": "GLM-4.5-Air"}
CAT = {"01": "imp.", "09": "com.", "10": "blank", "11": "ws"}
E = 16.0
rc = collections.defaultdict(set)
for l in (ROOT / "server/recheck_pass2_all.txt").open():
    p = l.split(); rc[(p[1], p[2])].add(p[3])
abl = {}
for r in csv.DictReader((P / "ablation_permodel_results/combined/per_model_category_summary.csv").open()):
    if r["model_family"] in FAM: abl[(r["model_family"], "%02d" % int(r["category_number"]))] = r
rows = []
for f in FAM:
    cfg = [r for r in csv.DictReader((ROOT / f"server/{f}/results/empirical_error_per_configuration.csv").open()) if r["Problem"] == "TMEB" and r["Level"] == "16"]
    sub = {r["Subset"]: r for r in csv.DictReader((ROOT / f"server/{f}/results/empirical_error_per_subset.csv").open())}
    for r in cfg:
        s = sub[r["Subset"]]; n = N[f]; ids = r["Categories"].split("+")
        if r.get("Source") == "ablation run":  # single-category set: the Section 2.2 measurement is the value (user rule 2026-11-28)
            ref0 = abl[(f, ids[0])]; nf = int(ref0["tasks"]) - int(ref0["correct"]); to = int(ref0["mode_timeout"]); np_ = 0
        else:
            fm = json.loads(s["Failure modes"]); failed = set(s["Failed tasks"].split())
            part = rc[(f, r["Subset"])]; assert part <= failed
            nf = len(failed); to = fm.get("timeout", 0); np_ = len(part)
        up = nf / n * 100; lo = (nf - np_) / n * 100; ex = (nf - np_) / (n - np_) * 100
        ref = abl[(f, ids[0])] if len(ids) == 1 else None
        rows.append(dict(model=f, beta=r["beta"], subset=r["Subset"], categories=r["Categories"], names="+".join(CAT.get(i, i) for i in ids), N=n,
            correct=n - nf, failures=nf, timeouts=to, partial_timeouts=np_, zero_pass_timeouts=to - np_, other_failures=nf - to,
            source=r.get("Source", ""), predicted=float(r["Predicted error (pp)"]), error_upper=round(up, 2), error_lower=round(lo, 2), error_verdict_only=round(ex, 2),
            within_upper=up <= E + 1e-9, within_lower=lo <= E + 1e-9, within_verdict_only=ex <= E + 1e-9,
            sec22_error=float(ref["ablation_error_percent"]) if ref else None, sec22_failures=(int(ref["tasks"]) - int(ref["correct"])) if ref else None,
            sec22_timeouts=int(ref["mode_timeout"]) if ref else None))
OUT.mkdir(exist_ok=True)
with (OUT / "timeout_bounds_e16.csv").open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
nz = [r for r in rows if r["beta"] != "0"]; z = [r for r in rows if r["beta"] == "0"]
summ = dict(configs_nonzero=len(nz), within_upper=sum(r["within_upper"] for r in nz), within_lower=sum(r["within_lower"] for r in nz),
            within_verdict_only=sum(r["within_verdict_only"] for r in nz), at_boundary_lower=[(r["model"], r["beta"]) for r in nz if abs(r["error_lower"] - E) < 1e-9],
            remaining=[(r["model"], r["beta"], r["names"], r["error_lower"]) for r in nz if not r["within_lower"]],
            partial_timeouts_total=sum(r["partial_timeouts"] for r in nz), distinct_sets=len({(r["model"], r["subset"]) for r in nz}),
            beta0=dict(n=len(z), within_lower=sum(r["within_lower"] for r in z), within_verdict_only=sum(r["within_verdict_only"] for r in z)),
            per_model_recheck_units={f: sum(len(v) for k, v in rc.items() if k[0] == f) for f in FAM})
json.dump(dict(rows=rows, summary=summ), (OUT / "timeout_bounds_e16.json").open("w"), indent=1)
# ---- table
def grp(rs):
    """merge rows of one model with identical subset into one row with a beta list"""
    out = []
    for r in rs:
        if out and out[-1]["subset"] == r["subset"] and (out[-1]["beta"] == "0") == (r["beta"] == "0"): out[-1]["betas"].append(r["beta"])
        else: out.append(dict(r, betas=[r["beta"]]))
    return out
def fb(bs): return ", ".join(bs)
def yn(b): return "yes" if b else "no"
L = []
L.append(r"\begin{table}[htbp]"); L.append(r"\centering"); L.append(r"\scriptsize"); L.append(r"\setlength{\tabcolsep}{2.5pt}")
L.append(r"\caption{Unresolved timeouts behind the TMEB exceedances at the $E=16$~pp budget on each model's own solved set (Section~\ref{sec:emp95-permodel}). ``Fail.'' is the number of incorrect units out of $N$; ``Timeouts'' splits them into units that time out on their first input (kept as failures) and units that passed at least one input before timing out and were still timing out after the single re-evaluation pass (the unresolved partial timeouts). The upper bound counts every timeout as a failure (the value reported in Section~\ref{sec:emp95-permodel}); the lower bound counts the unresolved partial timeouts as correct; the verdict-only rate removes them from the denominator. ``Ref.'' is the Section~\ref{sec:ablation-per-model} measurement of the same single-category variant (error in pp, with its failure and timeout counts). Rows at $\beta=0$ are the $\beta=0$ selections at the same budget; they are counted among the twelve $\beta=0$ misses, not among the sixteen. Set abbreviations: imp.\ import statements, com.\ comments, blank blank lines, ws whitespace formatting.}")
L.append(r"\label{tab:timeouts16}")
L.append(r"\begin{tabular}{llllrrrrrrrll}")
L.append(r"\toprule")
L.append(r" & & & & & \multicolumn{2}{c}{Timeouts} & \multicolumn{3}{c}{Error (pp)} & & \multicolumn{2}{c}{Within 16~pp} \\")
L.append(r"\cmidrule(lr){6-7} \cmidrule(lr){8-10} \cmidrule(lr){12-13}")
L.append(r"Model & $\beta$ & Selected set & $N$ & Fail. & first & partial & upper & lower & verdict & Ref. & upper & lower \\")
L.append(r"\midrule")
for f in FAM:
    rs = [r for r in rows if r["model"] == f]
    g = grp([r for r in rs if r["beta"] != "0"]) + grp([r for r in rs if r["beta"] == "0"])
    for i, r in enumerate(g):
        ref = f"{r['sec22_error']:.2f} ({r['sec22_failures']}/{r['sec22_timeouts']})" if r["sec22_error"] is not None else "--"
        L.append(f"{NAME[f] if i == 0 else ''} & {fb(r['betas'])} & {r['names']} & {r['N']} & {r['failures']} & {r['zero_pass_timeouts']} & {'--' if r['source'] == 'ablation run' else r['partial_timeouts']} & {r['error_upper']:.2f} & {r['error_lower']:.2f} & {r['error_verdict_only']:.2f} & {ref} & {yn(r['within_upper'])} & {yn(r['within_lower'])} \\\\")
    if f != FAM[-1]: L.append(r"\addlinespace[2pt]")
L.append(r"\bottomrule"); L.append(r"\end{tabular}"); L.append(r"\end{table}")
(FILES / "tab_timeout_bounds_e16.tex").write_text("\n".join(L) + "\n")
print(json.dumps(summ, indent=1))
for r in rows: print(r["model"], r["beta"], r["names"], r["failures"], r["timeouts"], r["partial_timeouts"], r["error_upper"], r["error_lower"], r["error_verdict_only"], r["sec22_error"], r["sec22_timeouts"])
