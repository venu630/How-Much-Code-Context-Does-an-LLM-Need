#!/usr/bin/env python3
"""
STAGE 5b / 6b / 7 -- budget sweep at fixed beta.

5b  empirical error per combination, mapped back to every (beta, budget) cell
6b  join with the measured token counts into the final 15-row table
7   one grouped bar chart per beta, error budget on the x-axis

Reads only this folder's frozen stage artefacts. No model is called and nothing
is re-scored.
"""
import csv, json, sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator

ROOT = Path("/ourdisk/hpc/synergy/research6302/dont_archive/qwen_tmeb_budgetsweep_empirical")
N_TASKS, B = 56, 54976
BETAS = ["0.4", "0.6", "0.8"]

pred = list(csv.DictReader((ROOT / "qwen_tmeb_budgetsweep_predictions.csv").open()))
assert len(pred) == 15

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

rows = []
for p in pred:
    sub = p["Subset ID"]
    e_f, e_e = float(p["Formula error (pp)"]), emp[sub]["e"]
    rows.append(dict(beta=p["beta"], budget=p["Error budget (pp)"], sub=sub,
                     cats=p["Selected category IDs"], names=p["Selected category names"],
                     n=int(p["|S|"]), e_f=e_f, correct=emp[sub]["correct"], e_e=e_e,
                     diff=e_e - e_f, calc_tok=int(p["Calculated tokens reduced"]),
                     calc_pct=float(p["Calculated token reduction %"])))
assert len(rows) == 15

with (ROOT / "qwen_tmeb_budgetsweep_empirical_error.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["beta", "Error budget (pp)", "Categories", "Formula Error",
                "Correct/56", "Empirical Error", "Error Difference"])
    for r in rows:
        w.writerow([r["beta"], r["budget"], r["cats"], "%.4f" % r["e_f"],
                    "%d/56" % r["correct"], "%.4f" % r["e_e"], "%+.4f" % r["diff"]])

# ---------------------------------------------------------------- STAGE 6b
tok = json.loads((ROOT / "token_counts/stage6_ablated_totals.json").read_text())
for r in rows:
    abl = tok[r["sub"]]["ablated_tokens"]
    assert tok[r["sub"]]["baseline_tokens"] == B
    r["emp_tok"] = B - abl
    r["emp_pct"] = 100.0 * r["emp_tok"] / B
    r["ablated"] = abl

with (ROOT / "qwen_tmeb_budgetsweep_final_results.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["beta", "Error budget (pp)", "Categories", "Formula Error", "Empirical Error",
                "Calculated Tokens Reduced", "Empirical Tokens Reduced",
                "Calculated Token %", "Empirical Token %"])
    for r in rows:
        w.writerow([r["beta"], r["budget"], r["cats"], "%.4f" % r["e_f"], "%.4f" % r["e_e"],
                    r["calc_tok"], r["emp_tok"], "%.4f" % r["calc_pct"], "%.4f" % r["emp_pct"]])

(ROOT / "tables").mkdir(exist_ok=True)
with (ROOT / "tables/qwen_tmeb_budgetsweep_final_results_extended.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["beta", "Error budget (pp)", "Subset ID", "Category IDs", "Category names", "|S|",
                "Formula Error (pp)", "Correct/56", "Empirical Error (pp)", "Error Difference (pp)",
                "Baseline tokens", "Ablated tokens", "Calculated tokens reduced",
                "Empirical tokens reduced", "Calculated token %", "Empirical token %",
                "Token difference (pp)", "Empirical error within budget"])
    for r in rows:
        w.writerow([r["beta"], r["budget"], r["sub"], r["cats"], r["names"], r["n"],
                    "%.4f" % r["e_f"], "%d/56" % r["correct"], "%.4f" % r["e_e"], "%+.4f" % r["diff"],
                    B, r["ablated"], r["calc_tok"], r["emp_tok"],
                    "%.4f" % r["calc_pct"], "%.4f" % r["emp_pct"],
                    "%+.4f" % (r["emp_pct"] - r["calc_pct"]),
                    "yes" if r["e_e"] <= float(r["budget"]) + 1e-9 else "no"])

# ---------------------------------------------------------------- STAGE 7
C_F, E_F = "#7ea6e0", "#2a78d6"
C_E, E_E = "#f0a07a", "#eb6834"
SURFACE, INK, INK2 = "#ffffff", "#111111", "#3f3f3f"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                     "axes.edgecolor": "#c9c9c9", "axes.linewidth": 0.8,
                     "pdf.fonttype": 42, "ps.fonttype": 42})

for beta in BETAS:
    d = [r for r in rows if r["beta"] == beta]
    d.sort(key=lambda r: float(r["budget"]))
    assert len(d) == 5
    budgets = [float(r["budget"]) for r in d]
    e_f = [r["e_f"] for r in d]; e_e = [r["e_e"] for r in d]

    fig, ax = plt.subplots(figsize=(11.0, 6.2), dpi=200)
    fig.patch.set_facecolor(SURFACE); ax.set_facecolor(SURFACE)
    x = list(range(5)); w, gap = 0.40, 0.012
    xf = [i - w/2 - gap for i in x]; xe = [i + w/2 + gap for i in x]
    ax.bar(xf, e_f, w, color=C_F, edgecolor=E_F, linewidth=1.4, zorder=3)
    ax.bar(xe, e_e, w, color=C_E, edgecolor=E_E, linewidth=1.4, zorder=3)

    top = max(budgets)
    ax.set_ylim(0, top * 1.17); ax.set_xlim(-0.62, 4.62)
    ax.set_xticks(x); ax.set_xticklabels(["%g" % b for b in budgets], fontsize=11.5, color=INK)
    ax.set_xlabel("Error budget (%)", fontsize=12.5, color=INK, labelpad=9)
    ax.set_ylabel("Error (%)", fontsize=12, color=INK, labelpad=9)
    ax.yaxis.set_major_locator(MaxNLocator(nbins=6, steps=[1, 2, 2.5, 5, 10]))
    ax.tick_params(axis="y", labelsize=10, colors=INK2, length=0)
    ax.tick_params(axis="x", length=0)
    ax.yaxis.grid(True, color="#e8e8e8", linewidth=0.8, zorder=0); ax.set_axisbelow(True)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9c9c9")

    # the budget is the x-variable, so the ceiling is drawn per group
    for i, Eb in zip(x, budgets):
        ax.hlines(Eb, i - 0.47, i + 0.47, color="#9a9a9a", linewidth=1.1,
                  linestyle=(0, (5, 4)), zorder=2)

    for xs, vals in ((xf, e_f), (xe, e_e)):
        for xi, v in zip(xs, vals):
            ax.text(xi, v + top * 0.018, "%.2f%%" % v, ha="center", va="bottom",
                    fontsize=10.5, fontweight="bold", color=INK, zorder=4)

    ax.legend(handles=[Patch(facecolor=C_F, edgecolor=E_F, linewidth=1.4, label="Formula Error"),
                       Patch(facecolor=C_E, edgecolor=E_E, linewidth=1.4, label="Empirical Error"),
                       Line2D([0], [0], color="#9a9a9a", linewidth=1.1,
                              linestyle=(0, (5, 4)), label="Error budget")],
              loc="upper left", bbox_to_anchor=(0.0, 1.0), frameon=False, ncol=3,
              columnspacing=1.6, fontsize=10.5, handlelength=1.6, handleheight=1.0,
              labelcolor=INK)
    ax.set_title("Qwen TMEB at $\\beta$ = %s:\n"
                 "Formula-Predicted vs Empirical Error across Error Budgets" % beta,
                 fontsize=14.5, color=INK, pad=16, linespacing=1.35)
    fig.tight_layout()
    stem = "qwen_tmeb_budgetsweep_beta%s_formula_vs_empirical" % beta.replace(".", "")
    fig.savefig(ROOT / (stem + ".png"), dpi=400, facecolor=SURFACE, bbox_inches="tight")
    fig.savefig(ROOT / (stem + ".pdf"), facecolor=SURFACE, bbox_inches="tight")
    plt.close(fig)
    print("wrote %s.{png,pdf}" % stem)

print("\n%-6s %-8s %-30s %12s %11s %13s %10s %10s" % (
    "beta","budget","categories","formulaErr","correct","empiricalErr","calcTok%","empTok%"))
for r in rows:
    print("%-6s %-8s %-30s %11.4f%% %8d/56 %12.4f%% %9.4f%% %9.4f%%" % (
        r["beta"], r["budget"], r["cats"], r["e_f"], r["correct"], r["e_e"],
        r["calc_pct"], r["emp_pct"]))
print("\nrows: 15 -> qwen_tmeb_budgetsweep_final_results.csv")
