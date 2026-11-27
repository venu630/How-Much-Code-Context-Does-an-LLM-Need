#!/usr/bin/env python3
"""Frontier figure for the per-model solved sets: 4 panels, one step curve per beta within E<=100 pp."""
import csv, collections, sys
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S = sys.argv[1]; OUT = sys.argv[2]
LAB = {"qwen": "Qwen3-Coder-Next (N=205)", "claude": "Claude Sonnet 4.6 (N=309)", "gpt": "GPT-5.4-mini (N=200)", "glm": "GLM-4.5-Air (N=161)"}
COLS = {"0": "#9a9a9a", "0.4": "#2a78d6", "0.6": "#1f9e6e", "0.8": "#e08a1e", "1": "#c0392b"}
fr = collections.defaultdict(list)
for r in csv.DictReader(open(f"{S}/frontier/pareto_frontiers.csv")):
    fr[(r["model_family"], r["beta"])].append((float(r["predicted_error_pp"]), float(r["reduction_pct"])))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "pdf.fonttype": 42})
fig, axes = plt.subplots(2, 2, figsize=(9.5, 7.2), dpi=200)
for ax, fam in zip(axes.flat, ["qwen", "claude", "gpt", "glm"]):
    for b in ["0", "0.4", "0.6", "0.8", "1"]:
        pts = [p for p in fr[(fam, b)] if p[0] <= 100]
        ax.step([p[0] for p in pts], [p[1] for p in pts], where="post", color=COLS[b], linewidth=1.6, label=r"$\beta=%s$" % b)
        ax.plot([p[0] for p in pts], [p[1] for p in pts], "o", color=COLS[b], markersize=2.2)
    ax.set_title(LAB[fam], fontsize=10); ax.set_xlim(0, 100); ax.set_ylim(0, 90); ax.grid(True, color="#e8e8e8", linewidth=0.8); ax.set_axisbelow(True)
    ax.set_xlabel(r"predicted error $E_\beta(S)$ (pp)"); ax.set_ylabel("token reduction (% of baseline)")
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.legend(loc="upper left", frameon=False, fontsize=8)
fig.tight_layout(); fig.savefig(OUT, bbox_inches="tight"); print("written", OUT)
