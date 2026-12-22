#!/usr/bin/env python3
# PORTED 2026-11-21 for empirical_bench_claude309_v1 (per-model empirical validation, claude N=309) from <SERVER_ROOT>/empirical_bench95_v1/scripts/stage6_final_table.py; substitutions in PORT_LOG.json.
"""STAGE 6b -- per-configuration comparison tables per model (TMEB and EMTT): predicted vs empirical error,
predicted (additive) vs empirical token reduction, constraint satisfaction. Reads the frozen stage artefacts only."""
import csv, json
from pathlib import Path
NEW = Path("<SERVER_ROOT>/empirical_bench_claude309_v1")
err = list(csv.DictReader((NEW / "results/empirical_error_per_configuration.csv").open())); assert len(err) == 50
tokj = json.loads((NEW / "token_counts/stage6_ablated_totals.json").read_text())
conf = {(r["model_family"], r["problem"], r["beta"], r["level"]): r for r in csv.DictReader((NEW / "selection/configurations.csv").open())}
(NEW / "tables").mkdir(exist_ok=True); summary = {}
for fam in ["claude"]:
    inp = {r["Category"]: r for r in csv.DictReader((NEW / "heuristics" / f"{fam}_strategy_inputs.csv").open())}
    B = {v["baseline_tokens"] for v in tokj[fam].values()}; assert len(B) == 1; B = B.pop()
    rows = []
    for e in err:
        if e["Model"] != fam: continue
        c = conf[(fam, e["Problem"], e["beta"], e["Level"])]; sub = e["Subset"]
        ids = [] if e["Categories"] == "(empty)" else e["Categories"].split("+")
        calc = sum(int(inp[i]["Token reduction (t_i)"]) for i in ids); assert calc == int(c["predicted_tokens_removed"]), (fam, sub, calc, c["predicted_tokens_removed"])
        abl = B - 0 if sub == "(empty)" else tokj[fam][sub]["ablated_tokens"]; empt = B - abl
        e_p, e_e = float(e["Predicted error (pp)"]), float(e["Empirical error (pp)"]); lvl = float(e["Level"])
        if e["Problem"] == "TMEB": pred_ok = e_p <= lvl + 1e-9; emp_ok = e_e <= lvl + 1e-9
        else: pred_ok = 100.0 * calc / B >= lvl - 1e-9; emp_ok = 100.0 * empt / B >= lvl - 1e-9
        rows.append(dict(problem=e["Problem"], beta=e["beta"], level=e["Level"], sub=sub, cats=e["Categories"], names=e["Names"], n=int(e["|S|"]), e_p=e_p, e_e=e_e, correct=e["Correct/309"],
                         diff=e_e - e_p, calc_tok=calc, calc_pct=100.0 * calc / B, emp_tok=empt, emp_pct=100.0 * empt / B, abl=abl, pred_ok=pred_ok, emp_ok=emp_ok))
    for prob, fname, lvlname, okname in (("TMEB", f"{fam}_final_results_tmeb.csv", "Error budget (pp)", "Empirical error within budget"), ("EMTT2", f"{fam}_final_results_emtt.csv", "Token target (%)", "Empirical reduction meets target")):
        sel = [r for r in rows if r["problem"] == prob]; assert len(sel) == 25
        with (NEW / "results" / fname).open("w", newline="") as f:
            w = csv.writer(f); w.writerow(["beta", lvlname, "Categories", "Predicted Error", "Empirical Error", "Correct/309", "Calculated Tokens Reduced", "Empirical Tokens Reduced", "Calculated Token %", "Empirical Token %", okname, "Predicted constraint satisfied"])
            for r in sel: w.writerow([r["beta"], r["level"], r["cats"], "%.4f" % r["e_p"], "%.4f" % r["e_e"], r["correct"], r["calc_tok"], r["emp_tok"], "%.4f" % r["calc_pct"], "%.4f" % r["emp_pct"], "yes" if r["emp_ok"] else "no", "yes" if r["pred_ok"] else "no"])
        summary[f"{fam}_{prob}"] = dict(configs=len(sel), empirical_constraint_ok=sum(r["emp_ok"] for r in sel), predicted_constraint_ok=sum(r["pred_ok"] for r in sel),
                                        mean_abs_error_diff_pp=round(sum(abs(r["diff"]) for r in sel) / len(sel), 3), mean_error_diff_pp=round(sum(r["diff"] for r in sel) / len(sel), 3),
                                        max_abs_token_diff_pp=round(max(abs(r["emp_pct"] - r["calc_pct"]) for r in sel), 4), baseline_tokens=B)
        print("== %s %s: empirical constraint satisfied %d/%d (predicted %d/%d); mean diff %+.2f pp, mean |diff| %.2f pp; max token model deviation %.3f pp" % (
            fam, prob, summary[f"{fam}_{prob}"]["empirical_constraint_ok"], len(sel), summary[f"{fam}_{prob}"]["predicted_constraint_ok"], len(sel), summary[f"{fam}_{prob}"]["mean_error_diff_pp"], summary[f"{fam}_{prob}"]["mean_abs_error_diff_pp"], summary[f"{fam}_{prob}"]["max_abs_token_diff_pp"]))
(NEW / "results/summary_final_tables.json").write_text(json.dumps(summary, indent=1) + "\n")
