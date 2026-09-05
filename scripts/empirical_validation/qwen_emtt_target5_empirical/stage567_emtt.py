#!/usr/bin/env python3
"""
STAGE 5b / 6b / 7 -- EMTT empirical error, final table and figure.

Reads only this folder's frozen stage artefacts. Nothing is re-scored and no
model is called. The figure carries no error-budget line: EMTT constrains the
TOKEN target, which lives on a different scale from the error axis, so the
constraint is reported as an annotation and in the table instead.
"""
import csv, glob, json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.ticker import MaxNLocator

ROOT = Path(__file__).resolve().parent.parent
N_TASKS, B = 56, 54976

PRED = sorted(ROOT.glob("qwen_emtt_target*_predictions.csv"))[0]
pred = list(csv.DictReader(PRED.open()))
assert len(pred) == 5
TARGET = float(pred[0]["Token target %"])
STEM = PRED.name.replace("_predictions.csv", "")
BETA_ORDER = [r["beta"] for r in pred]

# ---------------------------------------------------------------- STAGE 5b
emp = {}
for sub in sorted({r["Subset ID"] for r in pred}):
    d = ROOT / "evaluated_outputs/qwen" / sub
    summary = json.loads((d / "summary.json").read_text())
    recs = [json.loads(l) for l in (d / "results.jsonl").read_text().splitlines() if l.strip()]
    assert len(recs) == N_TASKS and len({r["task_id"] for r in recs}) == N_TASKS
    assert all(r["total_tests"] == 5 for r in recs)
    assert all(r["evaluation_target"] == "original benchmark masked.py" for r in recs)
    correct = sum(1 for r in recs if r["fully_correct"])
    assert correct == summary["fully_correct"] and summary["tasks"] == N_TASKS
    emp[sub] = dict(correct=correct, e=100.0 * (1.0 - correct / N_TASKS),
                    failures=summary["failure_modes"])

tok = json.loads((ROOT / "token_counts/stage6_ablated_totals.json").read_text())
rows = []
for p in pred:
    sub = p["Subset ID"]; abl = tok[sub]["ablated_tokens"]
    assert tok[sub]["baseline_tokens"] == B
    e_f, e_e = float(p["Formula error (pp)"]), emp[sub]["e"]
    rows.append(dict(beta=p["beta"], sub=sub, cats=p["Selected category IDs"],
                     names=p["Selected category names"], n=int(p["|S|"]),
                     e_f=e_f, correct=emp[sub]["correct"], e_e=e_e, diff=e_e - e_f,
                     calc_tok=int(p["Calculated tokens reduced"]),
                     calc_pct=float(p["Calculated token reduction %"]),
                     emp_tok=B - abl, emp_pct=100.0 * (B - abl) / B, ablated=abl,
                     met=p["Token target satisfied"]))
assert len(rows) == 5

with (ROOT / (STEM + "_empirical_error.csv")).open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["beta", "Token target %", "Categories", "Formula Error", "Correct/56",
                "Empirical Error", "Error Difference"])
    for r in rows:
        w.writerow([r["beta"], "%g" % TARGET, r["cats"], "%.4f" % r["e_f"],
                    "%d/56" % r["correct"], "%.4f" % r["e_e"], "%+.4f" % r["diff"]])

with (ROOT / (STEM + "_final_results.csv")).open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["beta", "Token target %", "Categories", "Formula Error", "Empirical Error",
                "Calculated Tokens Reduced", "Empirical Tokens Reduced",
                "Calculated Token %", "Empirical Token %"])
    for r in rows:
        w.writerow([r["beta"], "%g" % TARGET, r["cats"], "%.4f" % r["e_f"], "%.4f" % r["e_e"],
                    r["calc_tok"], r["emp_tok"], "%.4f" % r["calc_pct"], "%.4f" % r["emp_pct"]])

(ROOT / "tables").mkdir(exist_ok=True)
with (ROOT / "tables" / (STEM + "_extended.csv")).open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["beta", "Token target %", "Subset ID", "Category IDs", "Category names", "|S|",
                "Formula Error (pp)", "Correct/56", "Empirical Error (pp)", "Error Difference (pp)",
                "Baseline tokens", "Ablated tokens", "Calculated tokens reduced",
                "Empirical tokens reduced", "Calculated token %", "Empirical token %",
                "Token difference (pp)", "Modeled target satisfied", "Empirical target satisfied"])
    for r in rows:
        w.writerow([r["beta"], "%g" % TARGET, r["sub"], r["cats"], r["names"], r["n"],
                    "%.4f" % r["e_f"], "%d/56" % r["correct"], "%.4f" % r["e_e"], "%+.4f" % r["diff"],
                    B, r["ablated"], r["calc_tok"], r["emp_tok"],
                    "%.4f" % r["calc_pct"], "%.4f" % r["emp_pct"],
                    "%+.4f" % (r["emp_pct"] - r["calc_pct"]), r["met"],
                    "yes" if r["emp_pct"] >= TARGET - 1e-9 else "no"])

# ---------------------------------------------------------------- STAGE 7
C_F, E_F = "#7ea6e0", "#2a78d6"
C_E, E_E = "#f0a07a", "#eb6834"
SURFACE, INK, INK2 = "#ffffff", "#111111", "#3f3f3f"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                     "axes.edgecolor": "#c9c9c9", "axes.linewidth": 0.8,
                     "pdf.fonttype": 42, "ps.fonttype": 42})

e_f = [r["e_f"] for r in rows]; e_e = [r["e_e"] for r in rows]
fig, ax = plt.subplots(figsize=(11.0, 6.2), dpi=200)
fig.patch.set_facecolor(SURFACE); ax.set_facecolor(SURFACE)
x = list(range(5)); w, gap = 0.40, 0.012
xf = [i - w/2 - gap for i in x]; xe = [i + w/2 + gap for i in x]
ax.bar(xf, e_f, w, color=C_F, edgecolor=E_F, linewidth=1.4, zorder=3)
ax.bar(xe, e_e, w, color=C_E, edgecolor=E_E, linewidth=1.4, zorder=3)

top = max(e_f + e_e)
ax.set_ylim(0, top * 1.30); ax.set_xlim(-0.62, 4.62)
ax.set_xticks(x); ax.set_xticklabels(BETA_ORDER, fontsize=11.5, color=INK)
ax.set_xlabel(r"$\beta$", fontsize=13.5, color=INK, labelpad=9)
ax.set_ylabel("Error (%)", fontsize=12, color=INK, labelpad=9)
ax.yaxis.set_major_locator(MaxNLocator(nbins=6, steps=[1, 2, 2.5, 5, 10]))
ax.tick_params(axis="y", labelsize=10, colors=INK2, length=0)
ax.tick_params(axis="x", length=0)
ax.yaxis.grid(True, color="#e8e8e8", linewidth=0.8, zorder=0); ax.set_axisbelow(True)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#c9c9c9")

for xs, vals in ((xf, e_f), (xe, e_e)):
    for xi, v in zip(xs, vals):
        ax.text(xi, v + top * 0.022, "%.2f%%" % v, ha="center", va="bottom",
                fontsize=10.5, fontweight="bold", color=INK, zorder=4)

# EMTT constrains tokens, not error: state the constraint rather than draw it
ach = rows[0]["emp_pct"]
same = len({r["emp_pct"] for r in rows}) == 1
ax.text(4.58, top * 1.22,
        "token target %g%%  ·  achieved %s" % (
            TARGET, ("%.2f%%" % ach) if same else "%.2f--%.2f%%" % (
                min(r["emp_pct"] for r in rows), max(r["emp_pct"] for r in rows))),
        ha="right", va="top", fontsize=9.2, color="#7a7a7a", zorder=4)

ax.legend(handles=[Patch(facecolor=C_F, edgecolor=E_F, linewidth=1.4, label="Formula Error"),
                   Patch(facecolor=C_E, edgecolor=E_E, linewidth=1.4, label="Empirical Error")],
          loc="upper left", bbox_to_anchor=(0.0, 1.0), frameon=False, ncol=2,
          columnspacing=1.6, fontsize=10.5, handlelength=1.5, handleheight=1.0, labelcolor=INK)
ax.set_title("Qwen EMTT at %g%% Token Target:\nFormula-Predicted vs Empirical Error" % TARGET,
             fontsize=14.5, color=INK, pad=16, linespacing=1.35)
fig.tight_layout()
fig.savefig(ROOT / (STEM + "_formula_vs_empirical.png"), dpi=400, facecolor=SURFACE, bbox_inches="tight")
fig.savefig(ROOT / (STEM + "_formula_vs_empirical.pdf"), facecolor=SURFACE, bbox_inches="tight")
plt.close(fig)

print("%-6s %-18s %12s %10s %13s %11s %11s %s" % (
    "beta","categories","formulaErr","correct","empiricalErr","calcTok%","empTok%","met"))
for r in rows:
    print("%-6s %-18s %11.4f%% %8d/56 %12.4f%% %10.4f%% %10.4f%% %s" % (
        r["beta"], r["cats"], r["e_f"], r["correct"], r["e_e"], r["calc_pct"], r["emp_pct"], r["met"]))
print("\nwrote %s_{empirical_error,final_results}.csv and %s_formula_vs_empirical.{png,pdf}" % (STEM, STEM))
