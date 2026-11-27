#!/usr/bin/env python3
"""STAGE 7 -- predicted vs empirical error figures: per model and problem one composite (2 x 3 panels, one per level)
and the single panels. Usage: stage7_plot.py <results_dir> <figures_dir>. Reads <results_dir>/<fam>_final_results_{tmeb,emtt}.csv."""
import csv, sys
from pathlib import Path
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Patch; from matplotlib.ticker import MaxNLocator
RES = Path(sys.argv[1]); FIG = Path(sys.argv[2]); FIG.mkdir(parents=True, exist_ok=True)
LAB = {"qwen": "Qwen3-Coder-Next (N=205)", "claude": "Claude Sonnet 4.6 (N=309)", "gpt": "GPT-5.4-mini (N=200)", "glm": "GLM-4.5-Air (N=161)"}
C_F, E_F = "#7ea6e0", "#2a78d6"; C_E, E_E = "#f0a07a", "#eb6834"; INK, INK2 = "#111111", "#3f3f3f"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": "#c9c9c9", "axes.linewidth": 0.8, "pdf.fonttype": 42})
def panel(ax, data, title, ref_line=None, ref_label=None, note=None, label_fs=7.0):
    betas = [r["beta"] for r in data]; e_p = [float(r["Predicted Error"]) for r in data]; e_e = [float(r["Empirical Error"]) for r in data]
    x = list(range(len(data))); w = 0.40; gap = 0.012; xf = [i - w / 2 - gap for i in x]; xe = [i + w / 2 + gap for i in x]
    ax.bar(xf, e_p, w, color=C_F, edgecolor=E_F, linewidth=1.2, zorder=3); ax.bar(xe, e_e, w, color=C_E, edgecolor=E_E, linewidth=1.2, zorder=3)
    top = max([ref_line or 0] + e_p + e_e); top = top if top > 0 else 1.0
    ax.set_ylim(0, top * 1.32); ax.set_xlim(-0.62, len(data) - 0.38); ax.set_xticks(x); ax.set_xticklabels(betas, fontsize=10, color=INK)
    ax.set_xlabel(r"$\beta$", fontsize=11, color=INK, labelpad=6); ax.set_ylabel("Error (%)", fontsize=10, color=INK, labelpad=6)
    ax.yaxis.set_major_locator(MaxNLocator(nbins=6, steps=[1, 2, 2.5, 5, 10])); ax.tick_params(axis="y", labelsize=9, colors=INK2, length=0); ax.tick_params(axis="x", length=0)
    ax.yaxis.grid(True, color="#e8e8e8", linewidth=0.8, zorder=0); ax.set_axisbelow(True)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9c9c9")
    if ref_line is not None:
        ax.axhline(ref_line, color="#9a9a9a", linewidth=0.9, linestyle=(0, (5, 4)), zorder=2); ax.text(-0.58, ref_line * 1.018, ref_label, ha="left", va="bottom", fontsize=7.8, color="#7a7a7a", zorder=5, bbox=dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.85))
    if note: ax.text(len(data) - 0.42, top * 1.29, note, ha="right", va="top", fontsize=7.8, color="#7a7a7a", zorder=4)
    for xs, vals in ((xf, e_p), (xe, e_e)):
        for xi, v in zip(xs, vals): ax.text(xi, v + top * 0.02, "%.2f%%" % v, ha="center", va="bottom", fontsize=label_fs, fontweight="bold", color=INK, zorder=4)
    ax.legend(handles=[Patch(facecolor=C_F, edgecolor=E_F, linewidth=1.2, label="Formula Error"), Patch(facecolor=C_E, edgecolor=E_E, linewidth=1.2, label="Empirical Error")],
              loc="upper left", bbox_to_anchor=(0.0, 1.0), frameon=False, ncol=2, columnspacing=1.4, fontsize=8.5, handlelength=1.4, handleheight=0.9, labelcolor=INK)
    ax.set_title(title, fontsize=10.5, color=INK, pad=10, linespacing=1.3)
n = 0
for fam in (sys.argv[3].split(",") if len(sys.argv) > 3 else ["qwen", "claude", "gpt", "glm"]):
    for prob, key, kind in (("tmeb", "Error budget (pp)", "budget"), ("emtt", "Token target (%)", "target")):
        rows = list(csv.DictReader((RES / f"{fam}_final_results_{prob}.csv").open())); levels = sorted({r[key] for r in rows}, key=float); assert len(levels) == 5
        fig, axes = plt.subplots(3, 2, figsize=(10.5, 12.0), dpi=200); axes.flat[5].set_visible(False)
        for ax, lvl in zip(axes.flat, levels):
            data = sorted([r for r in rows if r[key] == lvl], key=lambda r: float(r["beta"]))
            if kind == "budget": panel(ax, data, "%s TMEB, $E=%g$ pp" % (LAB[fam], float(lvl)), ref_line=float(lvl), ref_label="%g pp error budget" % float(lvl))
            else:
                emp = sorted({float(r["Empirical Token %"]) for r in data}); ach = "%.2f%%" % emp[0] if len(emp) == 1 else "%.2f-%.2f%%" % (emp[0], emp[-1])
                panel(ax, data, (r"%s EMTT, $\tau=%g\%%$" % (LAB[fam], float(lvl))) + "\n" + ("token target %g%%, achieved %s" % (float(lvl), ach)))
        fig.tight_layout(w_pad=2.0, h_pad=2.4); fig.savefig(FIG / f"{fam}_{prob}_formula_vs_empirical_all.pdf", bbox_inches="tight"); fig.savefig(FIG / f"{fam}_{prob}_formula_vs_empirical_all.png", dpi=150, bbox_inches="tight"); plt.close(fig); n += 1
print("figures written:", n, "->", FIG)
