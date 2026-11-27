#!/usr/bin/env python3
"""STAGE 7 (LongCodeZip vs TMEB, common-95), laptop: main table + figures from the pulled results. Reads
server/results/lcz_error_per_configuration.csv, lcz_tokens_per_configuration.csv, lcz_error_by_mask_type.csv, server/selection/
calibrated_rates_<fam>.csv, selection/matched_rates_tmeb_bench95.csv and the per-task TMEB verdicts of the chosen sets (empirical_bench95/
server/results is not per task; the mask-type breakdown of TMEB uses server/tmeb_sets/<fam>/<set>/results.jsonl pulled from
empirical_bench95_v1/evaluation). Writes files/tab_lcz95_main.tex, files/tab_lcz95_pairs.tex, files/fig_lcz95_curve.pdf, files/fig_lcz95_masktype.pdf,
analysis/lcz95_main_table.csv, analysis/lcz95_pairs.csv, analysis/lcz95_mask_type.csv, analysis/lcz95_overhead.csv."""
import csv, json, statistics as st
from pathlib import Path
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
A = Path(__file__).resolve().parents[1]; SV = A / "server"; OUT = A.parents[0] / "files"; AN = A / "analysis"; AN.mkdir(exist_ok=True)
FAM = ["qwen", "claude", "gpt", "glm"]; LAB = {"qwen": "Qwen3-Coder-Next", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini", "glm": "GLM-4.5-Air"}
COL = {"qwen": "cQwen", "claude": "cClaude", "gpt": "cGPT", "glm": "cGLM"}; BUD = [5, 7, 11, 19, 41, 71]; N = 95
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": "#c9c9c9", "axes.linewidth": 0.8, "pdf.fonttype": 42})
INK, INK2 = "#111111", "#3f3f3f"; C_T, C_LC, C_LF = "#2a78d6", "#c8401f", "#f0a07a"
err = list(csv.DictReader((SV / "results/lcz_error_per_configuration.csv").open()))
tok = {(r["family"], r["config"]): r for r in csv.DictReader((SV / "results/lcz_tokens_per_configuration.csv").open())}
bym = [r for r in csv.DictReader((SV / "results/lcz_error_by_mask_type.csv").open()) if r["breakdown"] == "node_type"]
tmeb = {(r["model"], int(r["budget"])): r for r in csv.DictReader((A / "selection/matched_rates_tmeb_bench95.csv").open())}
cal = {}
for f in FAM:
    for r in csv.DictReader((SV / "selection" / f"calibrated_rates_{f}.csv").open()): cal[(f, int(r["budget"]))] = r
# ---- main table (per family: 6 calibrated rows + 4 fixed rows)
main = []
for f in FAM:
    rows = [r for r in err if r["family"] == f]
    for r in sorted(rows, key=lambda r: (r["kind"] != "calibrated", int(r["budget_pp"] or 0), -float(r["requested_rate"]))):
        t = tok[(f, r["config"])]
        row = dict(family=f, model=LAB[f], config=r["config"], kind=r["kind"], budget_pp=r["budget_pp"] or "", requested_rate=float(r["requested_rate"]),
                   lcz_reduction_visible_pct=float(t["reduction_visible_pct"]), lcz_reduction_prompt_pct=float(t["reduction_prompt_pct"]), lcz_correct=int(r["correct"]), lcz_error_pp=float(r["error_pp"]),
                   lcz_mask_reinserted=int(r["mask_reinserted"]), lcz_compression_seconds_mean=float(r["compression_seconds_mean"]), tmeb_set="", tmeb_beta="", tmeb_reduction_pct="", tmeb_error_pp="", tmeb_correct="", calib_trials="", calib_unreachable="")
        if r["kind"] == "calibrated":
            m = tmeb[(f, int(r["budget_pp"]))]; c = cal[(f, int(r["budget_pp"]))]
            row.update(tmeb_set=m["set"], tmeb_beta=m["beta"], tmeb_reduction_pct=float(m["meas_T"]), tmeb_error_pp=float(m["emp_err"]), tmeb_correct=m["correct"], calib_trials=c["trials"], calib_unreachable=c["unreachable"])
        main.append(row)
with (AN / "lcz95_main_table.csv").open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(main[0].keys())); w.writeheader(); w.writerows(main)
def fmt(x, nd=2): return ("%.*f" % (nd, x)) if x != "" else "--"
def setstr(s): return r"$\{\}$" if s in ("-", "") else s.replace("+", ",")
L = [r"\begin{table}[htbp]", r"\centering", r"\scriptsize", r"\setlength{\tabcolsep}{3pt}", r"\renewcommand{\arraystretch}{1.06}",
     r"\caption{TMEB versus LongCodeZip on the 95 common-solved problems. Budget-matched rows: the LongCodeZip retention rate was calibrated so that its measured visible-program reduction equals the measured reduction of the budget-aware TMEB set of Section~\ref{sec:betasel-common} at the same error budget $E$ (within 0.25 points); fixed rows use LongCodeZip's own rate setting. Reduction is measured with each model's own tokenizer or counter over the visible program (Vis.) and over the complete prompt (Prompt); error is the share of the 95 problems that fail the 200-input criterion. Time is the mean LongCodeZip scoring time per program on the GPU server.}",
     r"\label{tab:lcz95-main}", r"\begin{tabular}{@{}l l l r r r r r r r r@{}}", r"\toprule",
     r"Model & Config. & \multicolumn{3}{c}{TMEB (Sec.~\ref{sec:betasel-common})} & \multicolumn{6}{c}{LongCodeZip} \\", r"\cmidrule(lr){3-5}\cmidrule(lr){6-11}",
     r" & & Set & Red.\,\% & $E$ (pp) & Rate & Vis.\,\% & Prompt\,\% & Correct & $E$ (pp) & s/prog. \\", r"\midrule"]
for f in FAM:
    rows = [r for r in main if r["family"] == f]
    for i, r in enumerate(rows):
        name = ("$E{=}%s$\\,pp" % r["budget_pp"]) if r["kind"] == "calibrated" else ("rate %.1f" % r["requested_rate"])
        L.append(r"\cellcolor{%s}%s & %s & %s & %s & %s & %.4f & %.2f & %.2f & %d & %.2f & %.1f \\" % (COL[f], LAB[f] if i == 0 else "", name, setstr(r["tmeb_set"]) if r["kind"] == "calibrated" else "--", fmt(r["tmeb_reduction_pct"]), fmt(r["tmeb_error_pp"]), r["requested_rate"], r["lcz_reduction_visible_pct"], r["lcz_reduction_prompt_pct"], r["lcz_correct"], r["lcz_error_pp"], r["lcz_compression_seconds_mean"]))
    if f != "glm": L.append(r"\midrule")
L += [r"\bottomrule", r"\end{tabular}", r"\end{table}", ""]
(OUT / "tab_lcz95_main.tex").write_text("\n".join(L))
# ---- matched pairs: TMEB vs LCZ at (approximately) equal reduction
pairs = []
for f in FAM:
    for b in BUD:
        r = next(x for x in main if x["family"] == f and x["kind"] == "calibrated" and int(x["budget_pp"]) == b)
        d = r["lcz_error_pp"] - r["tmeb_error_pp"]
        pairs.append(dict(family=f, budget=b, tmeb_set=r["tmeb_set"], tmeb_T=r["tmeb_reduction_pct"], tmeb_E=r["tmeb_error_pp"], lcz_rate=r["requested_rate"], lcz_T=r["lcz_reduction_visible_pct"], lcz_E=r["lcz_error_pp"],
                          dT=round(r["lcz_reduction_visible_pct"] - r["tmeb_reduction_pct"], 4), dE=round(d, 4), winner="TMEB" if d > 1e-9 else ("LongCodeZip" if d < -1e-9 else "tie"),
                          tmeb_within="yes" if r["tmeb_error_pp"] <= b + 1e-9 else "no", lcz_within="yes" if r["lcz_error_pp"] <= b + 1e-9 else "no", unreachable=r["calib_unreachable"], trials=r["calib_trials"]))
with (AN / "lcz95_pairs.csv").open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(pairs[0].keys())); w.writeheader(); w.writerows(pairs)
L = [r"\begin{table}[htbp]", r"\centering", r"\footnotesize", r"\setlength{\tabcolsep}{3pt}",
     r"\caption{Budget-matched pairs: for every model and budget, the measured token reduction and error of the budget-aware TMEB set and of the calibrated LongCodeZip configuration, the difference in reduction (calibration residual) and in error (LongCodeZip minus TMEB, positive when TMEB is better), and whether each stays within the budget $E$.}",
     r"\label{tab:lcz95-pairs}", r"\begin{tabular}{l r r r r r r r r c c}", r"\toprule",
     r"Model & $E$ & TMEB red.\,\% & TMEB $E$ & LCZ red.\,\% & LCZ $E$ & $\Delta$red. & $\Delta E$ & Lower & TMEB $\le E$ & LCZ $\le E$ \\", r"\midrule"]
for f in FAM:
    for i, p in enumerate([p for p in pairs if p["family"] == f]):
        L.append(r"\cellcolor{%s}%s & %d & %.2f & %.2f & %.2f & %.2f & %+.2f & %+.2f & %s & %s & %s \\" % (COL[f], LAB[f] if i == 0 else "", p["budget"], p["tmeb_T"], p["tmeb_E"], p["lcz_T"], p["lcz_E"], p["dT"], p["dE"], {"LongCodeZip": "LCZ"}.get(p["winner"], p["winner"]), p["tmeb_within"], p["lcz_within"]))
    if f != "glm": L.append(r"\midrule")
L += [r"\bottomrule", r"\end{tabular}", r"\end{table}", ""]
(OUT / "tab_lcz95_pairs.tex").write_text("\n".join(L))
# ---- Fig 1: reduction vs error
n = len(FAM); fig, axes = plt.subplots(2, 2, figsize=(10.5, 8.2), dpi=200)
for ax, f in zip(axes.flat, FAM):
    rows = [r for r in main if r["family"] == f]
    tm = sorted([(r["tmeb_reduction_pct"], r["tmeb_error_pp"], int(r["budget_pp"])) for r in rows if r["kind"] == "calibrated"])
    cl = sorted([(r["lcz_reduction_visible_pct"], r["lcz_error_pp"], int(r["budget_pp"])) for r in rows if r["kind"] == "calibrated"])
    fx = sorted([(r["lcz_reduction_visible_pct"], r["lcz_error_pp"]) for r in rows if r["kind"] == "fixed"])
    ax.plot([x for x, _ in fx], [y for _, y in fx], "--^", color=C_LF, lw=1.2, ms=6, label="LongCodeZip, fixed rate", zorder=2)
    ax.plot([x for x, _, _ in cl], [y for _, y, _ in cl], "-s", color=C_LC, lw=1.7, ms=6.5, label="LongCodeZip, budget-matched (calibrated)", zorder=4)
    ax.plot([x for x, _, _ in tm], [y for _, y, _ in tm], "-o", color=C_T, lw=1.7, ms=6.5, label="TMEB, budget-aware set", zorder=5)
    for x, y, b in tm: ax.annotate("%d" % b, (x, y), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=7.5, color=C_T)
    ax.set_title(LAB[f], fontsize=10.5, color=INK); ax.set_xlabel("Measured token reduction of the visible program (%)", fontsize=9.5, color=INK); ax.set_ylabel("Error (pp of 95)", fontsize=9.5, color=INK)
    ax.yaxis.grid(True, color="#e8e8e8", lw=0.8); ax.set_axisbelow(True)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=8.5, colors=INK2); ax.yaxis.set_major_locator(MaxNLocator(nbins=6)); ax.set_xlim(left=-2)
axes.flat[0].legend(frameon=False, fontsize=8, loc="upper left")
fig.tight_layout(w_pad=1.6, h_pad=2.0); fig.savefig(OUT / "fig_lcz95_curve.pdf", bbox_inches="tight"); fig.savefig(AN / "fig_lcz95_curve.png", dpi=150, bbox_inches="tight"); plt.close(fig)
# ---- Fig 2: mask type (If/For/While), mean over the six budgets, TMEB vs calibrated LCZ
def tmeb_bytype(f, setstr_):
    if setstr_ in ("-", ""): return {"If": 0.0, "For": 0.0, "While": 0.0}
    p = SV / "tmeb_sets" / f / ("sub-" + setstr_.replace("+", "-")) / "results.jsonl"
    recs = [json.loads(l) for l in p.read_text().splitlines() if l.strip()]; assert len(recs) == N, (f, setstr_, len(recs))
    return {nt: 100.0 * (1 - sum(r["fully_correct"] for r in recs if r["node_type"] == nt) / max(1, sum(1 for r in recs if r["node_type"] == nt))) for nt in ("If", "For", "While")}
cmp_rows = []
for f in FAM:
    for b in BUD:
        cfg = "lcz_%s_b%02d" % (f, b); tb = tmeb_bytype(f, tmeb[(f, b)]["set"])
        for nt in ("If", "For", "While"):
            lz = next(r for r in bym if r["family"] == f and r["config"] == cfg and r["group"] == nt)
            cmp_rows.append(dict(family=f, budget_pp=b, node_type=nt, tasks=int(lz["tasks"]), tmeb_error_pp=round(tb[nt], 4), lcz_error_pp=float(lz["error_pp"])))
with (AN / "lcz95_mask_type.csv").open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(cmp_rows[0].keys())); w.writeheader(); w.writerows(cmp_rows)
fig, axes = plt.subplots(1, 4, figsize=(15.5, 3.9), dpi=200)
for ax, f in zip(axes.flat, FAM):
    xs = ["If", "For", "While"]; w_ = 0.38
    tv = [st.mean(r["tmeb_error_pp"] for r in cmp_rows if r["family"] == f and r["node_type"] == nt) for nt in xs]
    lv = [st.mean(r["lcz_error_pp"] for r in cmp_rows if r["family"] == f and r["node_type"] == nt) for nt in xs]
    ax.bar([i - w_ / 2 for i in range(3)], tv, w_, color="#7ea6e0", edgecolor=C_T, lw=1.2, label="TMEB", zorder=3); ax.bar([i + w_ / 2 for i in range(3)], lv, w_, color=C_LF, edgecolor=C_LC, lw=1.2, label="LongCodeZip (calibrated)", zorder=3)
    for i, (a_, b_) in enumerate(zip(tv, lv)):
        ax.text(i - w_ / 2, a_ + 0.3, "%.1f" % a_, ha="center", va="bottom", fontsize=8, color=INK); ax.text(i + w_ / 2, b_ + 0.3, "%.1f" % b_, ha="center", va="bottom", fontsize=8, color=INK)
    ax.set_xticks(range(3)); ax.set_xticklabels(xs); ax.set_title(LAB[f], fontsize=10.5, color=INK); ax.set_ylabel("Mean error over the six budgets (pp)", fontsize=9, color=INK)
    ax.yaxis.grid(True, color="#e8e8e8", lw=0.8); ax.set_axisbelow(True); ax.tick_params(length=0, labelsize=9, colors=INK2)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
axes.flat[0].legend(frameon=False, fontsize=8.5, loc="upper left")
fig.tight_layout(w_pad=1.6); fig.savefig(OUT / "fig_lcz95_masktype.pdf", bbox_inches="tight"); fig.savefig(AN / "fig_lcz95_masktype.png", dpi=150, bbox_inches="tight"); plt.close(fig)
# ---- overhead
log = [json.loads(l) for p in (SV / "compression").glob("compression_log_*.jsonl") for l in p.read_text().splitlines() if l.strip()]
with (AN / "lcz95_overhead.csv").open("w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["config", "units", "mean_seconds", "median_seconds", "max_seconds", "total_seconds"])
    for cfg in sorted({r["config"] for r in log}):
        s = sorted(r["compression_seconds"] for r in log if r["config"] == cfg); w.writerow([cfg, len(s), "%.3f" % st.mean(s), "%.3f" % st.median(s), "%.3f" % s[-1], "%.1f" % sum(s)])
    s = sorted(r["compression_seconds"] for r in log); w.writerow(["ALL", len(s), "%.3f" % st.mean(s), "%.3f" % st.median(s), "%.3f" % s[-1], "%.1f" % sum(s)])
print("STAGE7 DONE: pairs TMEB lower", sum(1 for p in pairs if p["winner"] == "TMEB"), "LCZ lower", sum(1 for p in pairs if p["winner"] == "LongCodeZip"), "ties", sum(1 for p in pairs if p["winner"] == "tie"))
