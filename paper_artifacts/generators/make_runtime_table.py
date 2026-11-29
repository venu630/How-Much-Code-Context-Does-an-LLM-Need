#!/usr/bin/env python3
"""Appendix table: per-configuration runtime of the exact MILP and the heuristics, from server/runtime_milp_vs_heuristic.csv."""
import csv
from pathlib import Path
A = Path(__file__).resolve().parent; OUT = A.parent / "files"
rows = list(csv.DictReader((A / "server/runtime_milp_vs_heuristic.csv").open()))
LAB = {"qwen": "Qwen3-Coder-Next", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini", "glm": "GLM-4.5-Air", "all": "All instances"}
def block(setname, title):
    L = [r"\multicolumn{5}{l}{\emph{%s}} \\" % title]
    for fam in ["qwen", "claude", "gpt", "glm"]:
        for prob in ("TMEB", "EMTT"):
            r = next(x for x in rows if x["instance_set"] == setname and x["model_family"] == fam and x["problem"] == prob)
            L.append(r"%s & %s & %.3f & %.4f & %.0f$\times$ \\" % (LAB[fam], prob if prob == "TMEB" else r"EMTT$_2$", float(r["milp_ms"]), float(r["heuristic_ms"]), float(r["speedup"])))
    L.append(r"\cmidrule(lr){1-5}")
    for prob in ("TMEB", "EMTT"):
        r = next(x for x in rows if x["instance_set"] == setname and x["model_family"] == "all" and x["problem"] == prob)
        L.append(r"All instances & %s & %.3f & %.4f & %.0f$\times$ \\" % (prob if prob == "TMEB" else r"EMTT$_2$", float(r["milp_ms"]), float(r["heuristic_ms"]), float(r["speedup"])))
    return L
n_c = sum(int(r["n_configs"]) for r in rows if r["instance_set"] == "common95" and r["model_family"] != "all")
n_p = sum(int(r["n_configs"]) for r in rows if r["instance_set"] == "permodel" and r["model_family"] != "all")
T = [r"\begin{table}[htbp]", r"\centering", r"\small",
     r"\caption{Per-configuration runtime (ms) of the exact MILP (HiGHS, model construction and solve) and of the heuristics (TMEB: Ceiling-Sweep Greedy; EMTT$_2$: greedy covering, cleanup and swap pass) with the eleven categories, averaged over the configurations of each instance and problem: 30 per row on the common-95 instances (Section~\ref{sec:heur95-common}, %d configurations) and 25 per row on the per-model instances (Section~\ref{sec:heur95-permodel}, %d configurations). Each configuration was timed over 20 (MILP) and 200 (heuristic) repetitions.}" % (n_c, n_p),
     r"\label{tab:runtime-milp}", r"\begin{tabular}{l l r r r}", r"\toprule", r"Instance & Problem & MILP (ms) & Heuristic (ms) & Speedup \\", r"\midrule"]
T += block("common95", "Common-95 instances") + [r"\midrule"] + block("permodel", "Per-model instances (205 / 309 / 200 / 161 problems)") + [r"\bottomrule", r"\end{tabular}", r"\end{table}"]
(OUT / "tab_runtime_milp.tex").write_text("\n".join(T) + "\n")
S = r"""\section{MILP versus heuristic runtime}
\label{app:runtime}
Table~\ref{tab:runtime-milp} gives the per-configuration runtime of the exact MILP of Sections~\ref{sec:heur95-common} and \ref{sec:heur95-permodel} and of the corresponding heuristic, measured on the project server (Python 3.12.3, HiGHS 1.16.0 through \texttt{highspy}) with the eleven-category instances of every model. The MILP time includes building the model (eleven binary variables, one ceiling variable, twelve constraints) and solving it; the heuristic time is the complete selection, including the swap pass of EMTT$_2$. Both are far below the cost of a single model call, so the choice between them is one of exactness, not of time: the heuristics are two orders of magnitude faster for TMEB and one to two orders faster for EMTT$_2$, and Sections~\ref{sec:heur95-common} and \ref{sec:heur95-permodel} show where they fall short of the optimum. The measurements are in \texttt{runtime\_milp\_heuristic\_v1/runtime\_milp\_vs\_heuristic.csv} on the project server (script \texttt{time\_milp\_vs\_heuristic.py}, environment in \texttt{runtime\_env.json}).

\input{tab_runtime_milp}
"""
(OUT / "section_runtime_appendix.tex").write_text(S); print("written", n_c, n_p)
