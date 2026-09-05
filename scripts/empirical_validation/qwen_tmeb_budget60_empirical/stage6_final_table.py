#!/usr/bin/env python3
"""
STAGE 6b -- assemble the final five-row comparison table.

Joins, per beta:
  formula error      E_beta(S)              Stage 2
  empirical error    100*(1-correct/56)     Stage 5
  calculated tokens  sum_{i in S} t_i       Stage 2  (additive model)
  empirical tokens   B - A_tokens(S)        Stage 6  (Qwen native tokenizer)
Nothing is recomputed from scratch; every field is read from the frozen stage
artefacts and cross-checked.
"""
import csv, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
B = 54976

pred = list(csv.DictReader((ROOT / "qwen_tmeb_budget60_predictions.csv").open()))
err  = list(csv.DictReader((ROOT / "qwen_tmeb_budget60_empirical_error.csv").open()))
tokj = json.loads((ROOT / "token_counts/stage6_ablated_totals.json").read_text())
assert len(pred) == 5 and len(err) == 5

# independent recomputation of sum t_i from the Stage 1 inputs
inp = {r["Category"]: r for r in csv.DictReader((ROOT / "qwen_strategy_inputs.csv").open())}

rows = []
for p, e in zip(pred, err):
    assert p["beta"] == e["beta"] and p["Selected category IDs"] == e["Categories"]
    ids = p["Selected category IDs"].split("+")
    sub = "sub_" + "_".join(ids)
    calc = sum(int(inp[i]["Token reduction (t_i)"]) for i in ids)
    assert calc == int(p["Calculated tokens reduced"]), (sub, calc)
    abl = tokj[sub]["ablated_tokens"]
    assert tokj[sub]["baseline_tokens"] == B
    empt = B - abl
    rows.append(dict(
        beta=p["beta"], cats=p["Selected category IDs"], names=p["Selected category names"],
        n=int(p["|S|"]), sub=sub,
        e_f=float(p["Formula error (pp)"]), e_e=float(e["Empirical Error"]),
        correct=e["Correct/56"], diff=float(e["Error Difference"]),
        calc_tok=calc, calc_pct=100.0*calc/B,
        emp_tok=empt, emp_pct=100.0*empt/B,
        ablated_tokens=abl))
assert len(rows) == 5

out = ROOT / "qwen_tmeb_budget60_final_results.csv"
with out.open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["beta", "Categories", "Formula Error", "Empirical Error",
                "Calculated Tokens Reduced", "Empirical Tokens Reduced",
                "Calculated Token %", "Empirical Token %"])
    for r in rows:
        w.writerow([r["beta"], r["cats"], "%.4f" % r["e_f"], "%.4f" % r["e_e"],
                    r["calc_tok"], r["emp_tok"],
                    "%.4f" % r["calc_pct"], "%.4f" % r["emp_pct"]])

ext = ROOT / "tables" / "qwen_tmeb_budget60_final_results_extended.csv"
with ext.open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["beta", "Error budget (pp)", "Subset ID", "Category IDs", "Category names",
                "|S|", "Formula Error (pp)", "Correct/56", "Empirical Error (pp)",
                "Error Difference (pp)", "Baseline tokens", "Ablated tokens",
                "Calculated tokens reduced", "Empirical tokens reduced",
                "Token difference (tokens)", "Calculated token %", "Empirical token %",
                "Token difference (pp)", "Empirical error within 10 pp budget"])
    for r in rows:
        w.writerow([r["beta"], 10, r["sub"], r["cats"], r["names"], r["n"],
                    "%.4f" % r["e_f"], r["correct"], "%.4f" % r["e_e"], "%+.4f" % r["diff"],
                    B, r["ablated_tokens"], r["calc_tok"], r["emp_tok"],
                    r["emp_tok"]-r["calc_tok"], "%.4f" % r["calc_pct"], "%.4f" % r["emp_pct"],
                    "%+.4f" % (r["emp_pct"]-r["calc_pct"]),
                    "yes" if r["e_e"] <= 10 + 1e-9 else "no"])

print("%-6s %-14s %14s %15s %12s %12s %11s %11s" % (
    "beta","Categories","Formula Error","Empirical Error","Calc Tokens","Emp Tokens","Calc Tok%","Emp Tok%"))
for r in rows:
    print("%-6s %-14s %11.4f pp %12.4f pp %12d %12d %10.4f%% %10.4f%%" % (
        r["beta"], r["cats"], r["e_f"], r["e_e"], r["calc_tok"], r["emp_tok"],
        r["calc_pct"], r["emp_pct"]))
print("\nrows: %d -> %s" % (len(rows), out))
print("extended table -> %s" % ext)
