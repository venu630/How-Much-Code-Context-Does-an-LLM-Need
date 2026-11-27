#!/usr/bin/env python3
"""Analysis of the per-model empirical results (empirical_permodel/server/<fam>/results): effective beta per multi-category set,
single-category sets vs Section 2.2 inputs, misses by beta and level, token-model deviation, failure modes. Writes
analysis/sets_effective_beta_permodel.csv and analysis/summary_permodel.json; prints a summary. Used by write_section_emppm.py."""
import csv, json, statistics as st, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; OUT = ROOT / "analysis"; OUT.mkdir(exist_ok=True)
FAM = ["qwen", "claude", "gpt", "glm"]; N = {"qwen": 205, "claude": 309, "gpt": 200, "glm": 161}
INP = ROOT.parent / "heuristics_permodel/server/inputs"
inp = {f: {r["Category"]: r for r in csv.DictReader((INP / f"{f}_strategy_inputs.csv").open())} for f in FAM}
S = {"per_model": {}}; rows = []
for f in FAM:
    R = ROOT / "server" / f / "results"
    cfg = list(csv.DictReader((R / "empirical_error_per_configuration.csv").open())); assert len(cfg) == 50, (f, len(cfg))
    sub = {r["Subset"]: r for r in csv.DictReader((R / "empirical_error_per_subset.csv").open())}
    tm = list(csv.DictReader((R / f"{f}_final_results_tmeb.csv").open())); em = list(csv.DictReader((R / f"{f}_final_results_emtt.csv").open()))
    summ = json.load((R / "summary_final_tables.json").open())
    d = {"N": N[f], "tmeb": summ[f"{f}_TMEB"], "emtt": summ[f"{f}_EMTT2"]}
    # distinct sets, effective beta
    seen = set(); multi = []; single = []
    for r in cfg:
        if r["Subset"] in seen or r["Categories"] == "(empty)": continue
        seen.add(r["Subset"]); ids = r["Categories"].split("+"); e = [float(inp[f][i]["Error (e_i) pp"]) for i in ids]
        mx, sm, emp = max(e), sum(e), float(r["Empirical error (pp)"]); beff = None if len(ids) == 1 else (emp - mx) / (sm - mx)
        rec = dict(model=f, subset=r["Subset"], n=len(ids), max_e=mx, sum_e=sm, emp=emp, beta_eff=beff, correct=r[f"Correct/{N[f]}"], failures=sub[r["Subset"]]["Failure modes"]); rows.append(rec)
        (multi if len(ids) > 1 else single).append(rec)
    be = [r["beta_eff"] for r in multi]
    d["sets"] = len(seen); d["multi_sets"] = len(multi); d["beta_eff_median"] = st.median(be); d["beta_eff_mean"] = st.mean(be)
    d["within_bracket"] = sum(1 for r in multi if r["max_e"] - 1e-9 <= r["emp"] <= r["sum_e"] + 1e-9); d["below_max"] = sum(1 for r in multi if r["emp"] < r["max_e"] - 1e-9); d["above_sum"] = sum(1 for r in multi if r["emp"] > r["sum_e"] + 1e-9)
    d["singles"] = [dict(subset=r["subset"], name=inp[f][r["subset"].split("-")[1]]["Name"], table_e=r["max_e"], emp=r["emp"], correct=r["correct"]) for r in single]
    # by beta
    d["by_beta"] = {}
    for prob in ("TMEB", "EMTT2"):
        for b in ("0", "0.4", "0.6", "0.8", "1"):
            sel = [r for r in cfg if r["Problem"] == prob and r["beta"] == b and r["Categories"] != "(empty)"]
            dd = [float(r["Error difference (pp)"]) for r in sel]
            miss = sum(1 for r in sel if float(r["Empirical error (pp)"]) > float(r["Level"]) + 1e-9) if prob == "TMEB" else None
            d["by_beta"][f"{prob}_{b}"] = dict(n=len(sel), mean_diff=st.mean(dd), mean_abs=st.mean(map(abs, dd)), max_over=max(dd), max_under=min(dd), misses=miss)
    d["tmeb_misses"] = [dict(beta=r["beta"], E=r["Level"], set=r["Categories"], pred=float(r["Predicted error (pp)"]), emp=float(r["Empirical error (pp)"]), correct=r[f"Correct/{N[f]}"]) for r in cfg if r["Problem"] == "TMEB" and float(r["Empirical error (pp)"]) > float(r["Level"]) + 1e-9]
    d["emtt_short"] = [dict(beta=r["beta"], tau=r["Token target (%)"], set=r["Categories"], calc=float(r["Calculated Token %"]), emp=float(r["Empirical Token %"])) for r in em if r["Empirical reduction meets target"] == "no"]
    d["by_level"] = {}
    for L in ("5", "7", "16", "48", "80"):
        sel = [r for r in cfg if r["Problem"] == "TMEB" and r["Level"] == L and r["beta"] != "0" and r["Categories"] != "(empty)"]
        d["by_level"][L] = dict(n=len(sel), misses=sum(1 for r in sel if float(r["Empirical error (pp)"]) > float(L) + 1e-9), mean_diff=st.mean(float(r["Error difference (pp)"]) for r in sel) if sel else None)
    d["token_dev"] = max(abs(float(r["Empirical Token %"]) - float(r["Calculated Token %"])) for r in tm + em if r["Categories"] != "(empty)")
    d["token_below_sum"] = sum(1 for r in tm + em if r["Categories"] != "(empty)" and float(r["Empirical Token %"]) < float(r["Calculated Token %"]) - 1e-9)
    d["token_nonempty"] = sum(1 for r in tm + em if r["Categories"] != "(empty)")
    c = collections.Counter(); n_fail = 0
    for s_id, v in sub.items():
        if s_id == "(empty)": continue
        for k, cnt in json.loads(v["Failure modes"]).items(): c[k] += cnt; n_fail += cnt
    d["failures"] = dict(c); d["failed_units"] = n_fail; d["units"] = N[f] * len(seen)
    S["per_model"][f] = d
with (OUT / "sets_effective_beta_permodel.csv").open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
json.dump(S, (OUT / "summary_permodel.json").open("w"), indent=1)
for f in FAM:
    d = S["per_model"][f]
    print(f"== {f}: sets {d['sets']} (multi {d['multi_sets']}), beta_eff median {d['beta_eff_median']:.2f} mean {d['beta_eff_mean']:.2f}; bracket {d['within_bracket']} below {d['below_max']} above {d['above_sum']}; TMEB ok {d['tmeb']['empirical_constraint_ok']}/25 EMTT ok {d['emtt']['empirical_constraint_ok']}/25; token dev {d['token_dev']:.2f}; failed {d['failed_units']}/{d['units']} {d['failures']}")
    for s_ in d["singles"]: print("   single", s_)
    for k, v in d["by_beta"].items(): print("   %-10s n=%d mean %+.2f |mean| %.2f over %+.2f under %+.2f misses %s" % (k, v["n"], v["mean_diff"], v["mean_abs"], v["max_over"], v["max_under"], v["misses"]))
    print("   by level:", {k: (v["misses"], v["n"]) for k, v in d["by_level"].items()})
    print("   EMTT shortfalls:", d["emtt_short"])
