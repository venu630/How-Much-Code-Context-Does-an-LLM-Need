#!/usr/bin/env python3
"""Local analysis of the empirical_bench95_v1 results: effective beta per multi-category set, single-category sets vs
Table-10 inputs, misses by beta, signed/absolute differences by beta and by level. Writes analysis/*.csv + prints a summary."""
import csv, json, statistics as st
from pathlib import Path
R = Path("server/results"); INP = Path("../heuristics_bench95/server/inputs"); OUT = Path("analysis"); OUT.mkdir(exist_ok=True)
FAM = ["qwen", "claude", "gpt", "glm"]
inp = {f: {r["Category"]: r for r in csv.DictReader((INP / f"{f}_strategy_inputs.csv").open())} for f in FAM}
cfg = list(csv.DictReader((R / "empirical_error_per_configuration.csv").open())); assert len(cfg) == 240
sub = {(r["Model"], r["Subset"]): r for r in csv.DictReader((R / "empirical_error_per_subset.csv").open())}
# per distinct set
rows = []; seen = set()
for r in cfg:
    k = (r["Model"], r["Subset"])
    if k in seen or r["Categories"] == "(empty)": continue
    seen.add(k); f = r["Model"]; ids = r["Categories"].split("+"); e = [float(inp[f][i]["Error (e_i) pp"]) for i in ids]
    mx, sm, emp = max(e), sum(e), float(r["Empirical error (pp)"])
    beff = None if len(ids) == 1 else (emp - mx) / (sm - mx)
    rows.append(dict(model=f, subset=r["Subset"], n=len(ids), max_e=mx, sum_e=sm, emp=emp, beta_eff=beff, correct=r["Correct/95"], failures=sub[k]["Failure modes"]))
with (OUT / "sets_effective_beta.csv").open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print("== distinct non-empty sets:", len(rows))
for f in FAM:
    multi = [r for r in rows if r["model"] == f and r["n"] > 1]; single = [r for r in rows if r["model"] == f and r["n"] == 1]
    be = [r["beta_eff"] for r in multi]; within = sum(1 for r in multi if r["max_e"] - 1e-9 <= r["emp"] <= r["sum_e"] + 1e-9)
    above_sum = sum(1 for r in multi if r["emp"] > r["sum_e"] + 1e-9); below_max = sum(1 for r in multi if r["emp"] < r["max_e"] - 1e-9)
    print("%s: multi sets %d, beta_eff median %.2f mean %.2f min %.2f max %.2f; emp within [max,sum] %d, below max %d, above sum %d" % (f, len(multi), st.median(be), st.mean(be), min(be), max(be), within, below_max, above_sum))
    for r in single:
        i = r["subset"].split("-")[1]; print("   single %s (%s): table-10 error %.2f, empirical %.2f (%s)" % (r["subset"], inp[f][i]["Name"], r["max_e"], r["emp"], r["correct"]))
# misses and diffs by beta and by problem
print("== TMEB/EMTT by beta")
for prob in ("TMEB", "EMTT2"):
    for b in ("0", "0.4", "0.6", "0.8", "1"):
        sel = [r for r in cfg if r["Problem"] == prob and r["beta"] == b and r["Categories"] != "(empty)"]
        d = [float(r["Error difference (pp)"]) for r in sel]
        if prob == "TMEB": miss = sum(1 for r in sel if float(r["Empirical error (pp)"]) > float(r["Level"]) + 1e-9)
        else: miss = "-"
        print("  %s beta=%s: n=%d mean diff %+.2f, mean|diff| %.2f, max over %+.2f, max under %+.2f, budget misses %s" % (prob, b, len(sel), st.mean(d), st.mean(map(abs, d)), max(d), min(d), miss))
print("== TMEB misses detail")
for r in cfg:
    if r["Problem"] == "TMEB" and float(r["Empirical error (pp)"]) > float(r["Level"]) + 1e-9:
        print("  %s beta=%s E=%s set=%s pred %.2f emp %.2f (%s)" % (r["Model"], r["beta"], r["Level"], r["Categories"], float(r["Predicted error (pp)"]), float(r["Empirical error (pp)"]), r["Correct/95"]))
print("== EMTT target shortfalls")
for f in FAM:
    for r in csv.DictReader((R / f"{f}_final_results_emtt.csv").open()):
        if r["Empirical reduction meets target"] == "no": print("  %s beta=%s tau=%s set=%s calc %.2f emp %.2f" % (f, r["beta"], r["Token target (%)"], r["Categories"], float(r["Calculated Token %"]), float(r["Empirical Token %"])))
# by level
print("== TMEB by budget (beta>=0.4): misses / n, mean diff")
for L in ("5", "7", "11", "19", "41", "71"):
    sel = [r for r in cfg if r["Problem"] == "TMEB" and r["Level"] == L and r["beta"] != "0" and r["Categories"] != "(empty)"]
    print("  E=%s: n=%d misses %d mean diff %+.2f" % (L, len(sel), sum(1 for r in sel if float(r["Empirical error (pp)"]) > float(L) + 1e-9), st.mean(float(r["Error difference (pp)"]) for r in sel)))
# failure modes overall per model
print("== failure modes over all units")
import collections
for f in FAM:
    c = collections.Counter(); n = 0
    for (m, s), v in sub.items():
        if m != f or s == "(empty)": continue
        for k, cnt in json.loads(v["Failure modes"]).items(): c[k] += cnt; n += cnt
    print("  %s: failed %d of %d: %s" % (f, n, 95 * len([1 for (m, s) in sub if m == f and s != "(empty)"]), dict(c)))
