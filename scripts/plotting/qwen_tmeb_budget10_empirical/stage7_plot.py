#!/usr/bin/env python3
"""
STAGE 7 -- the single requested grouped bar chart.

Formula-predicted vs empirical error for the five TMEB selections at a 10 pp
error budget. Every number is read from qwen_tmeb_budget10_final_results.csv;
nothing is recomputed or hard-coded. No other plot is produced.

Labelling: the error value sits above the bar it belongs to, in per cent.
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.ticker import MaxNLocator

ROOT = Path(__file__).resolve().parent.parent

# Budget, beta order and file names are read from this experiment's own stage
# outputs, so one implementation serves every error budget.
PRED  = sorted(ROOT.glob("qwen_tmeb_budget*_predictions.csv"))[0]
FINAL = sorted(ROOT.glob("qwen_tmeb_budget*_final_results.csv"))[0]
_pred = list(csv.DictReader(PRED.open()))
BUDGET = float(_pred[0]["Error budget (pp)"])
BETA_ORDER = [r["beta"] for r in _pred]

# Pastel fills, each outlined in its saturated parent hue. The fills alone sit
# below the 3:1 contrast floor against white, so the outline carries the mark
# definition; the pair still clears the separation floors (normal-vision
# DeltaE 20.5, worst CVD DeltaE 15.5).
C_FORMULA,   E_FORMULA   = "#7ea6e0", "#2a78d6"
C_EMPIRICAL, E_EMPIRICAL = "#f0a07a", "#eb6834"
SURFACE = "#ffffff"
INK, INK2 = "#111111", "#3f3f3f"

rows = {r["beta"]: r for r in csv.DictReader(FINAL.open())}
assert len(rows) == 5 and set(rows) == set(BETA_ORDER), sorted(rows)
data = [rows[b] for b in BETA_ORDER]

e_f = [float(r["Formula Error"]) for r in data]
e_e = [float(r["Empirical Error"]) for r in data]

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10,
    "axes.edgecolor": "#c9c9c9", "axes.linewidth": 0.8,
    "pdf.fonttype": 42, "ps.fonttype": 42,
})

fig, ax = plt.subplots(figsize=(11.0, 6.2), dpi=200)
fig.patch.set_facecolor(SURFACE); ax.set_facecolor(SURFACE)

x = list(range(5))
w = 0.40
gap = 0.012                       # 2 px surface gap between adjacent bars
xf = [i - w/2 - gap for i in x]
xe = [i + w/2 + gap for i in x]

bf = ax.bar(xf, e_f, w, color=C_FORMULA, edgecolor=E_FORMULA,
            linewidth=1.4, zorder=3)
be = ax.bar(xe, e_e, w, color=C_EMPIRICAL, edgecolor=E_EMPIRICAL,
            linewidth=1.4, zorder=3)

ax.set_ylim(0, max(BUDGET, max(e_f + e_e)) * 1.17)
ax.set_xlim(-0.62, 4.62)
ax.set_xticks(x)
ax.set_xticklabels(BETA_ORDER, fontsize=11.5, color=INK)
ax.set_xlabel(r"$\beta$", fontsize=13.5, color=INK, labelpad=9)
ax.set_ylabel("Error (%)", fontsize=12, color=INK, labelpad=9)
ax.yaxis.set_major_locator(MaxNLocator(nbins=6, steps=[1, 2, 2.5, 5, 10]))
ax.tick_params(axis="y", labelsize=10, colors=INK2, length=0)
ax.tick_params(axis="x", length=0)
ax.yaxis.grid(True, color="#e8e8e8", linewidth=0.8, zorder=0)
ax.set_axisbelow(True)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#c9c9c9")

# 10 pp error budget reference
ax.axhline(BUDGET, color="#9a9a9a", linewidth=0.9, linestyle=(0, (5, 4)), zorder=2)
ax.text(4.58, BUDGET * 1.018, "%g%% error budget" % BUDGET, ha="right",
        va="bottom", fontsize=8.8, color="#7a7a7a", zorder=4)

# ---- error value above its own bar, in per cent ----------------------------
for xs, vals in ((xf, e_f), (xe, e_e)):
    for xi, v in zip(xs, vals):
        ax.text(xi, v + BUDGET * 0.020, "%.2f%%" % v, ha="center", va="bottom",
                fontsize=11.0, fontweight="bold", color=INK, zorder=4)

# ---- legend, exactly the two requested labels -------------------------------
ax.legend(handles=[Patch(facecolor=C_FORMULA, edgecolor=E_FORMULA,
                         linewidth=1.4, label="Formula Error"),
                   Patch(facecolor=C_EMPIRICAL, edgecolor=E_EMPIRICAL,
                         linewidth=1.4, label="Empirical Error")],
          loc="upper left", bbox_to_anchor=(0.0, 1.0), frameon=False,
          ncol=2, columnspacing=1.6,
          fontsize=10.5, handlelength=1.5, handleheight=1.0, labelcolor=INK)

ax.set_title("Qwen TMEB at %g%% Error Budget:\n"
             "Formula-Predicted vs Empirical Error" % BUDGET,
             fontsize=14.5, color=INK, pad=16, linespacing=1.35)

fig.tight_layout()
stem = FINAL.name.replace("_final_results.csv", "_formula_vs_empirical")
png = ROOT / (stem + ".png")
pdf = ROOT / (stem + ".pdf")
fig.savefig(png, dpi=400, facecolor=SURFACE, bbox_inches="tight")
fig.savefig(pdf, facecolor=SURFACE, bbox_inches="tight")
plt.close(fig)
print("wrote %s" % png)
print("wrote %s" % pdf)
print("bars: %d (5 beta x 2 series)" % (len(bf) + len(be)))
