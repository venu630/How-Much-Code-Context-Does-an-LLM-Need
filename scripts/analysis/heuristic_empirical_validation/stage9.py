#!/usr/bin/env python3
"""
STAGE 9 -- restore the original 40 heuristic selection rows and compare each
model's predictions against that SAME model's empirical execution.

A subset executed once for a model supplies its measurement to every source row
of that model. Measurements are never shared across models.
"""
import csv, json
from pathlib import Path

NEW = Path("/ourdisk/hpc/synergy/research6302/dont_archive/heuristic_empirical_validation_v1")
MODELS = ["Qwen3-Coder-Next-Q8_0","Claude-Sonnet-4.6","GPT-5.4-mini","GLM-4.5-Air-Q5_K_M"]
SH = {"Qwen3-Coder-Next-Q8_0":"Qwen","Claude-Sonnet-4.6":"Claude",
      "GPT-5.4-mini":"GPT","GLM-4.5-Air-Q5_K_M":"GLM"}
BETAS = ["0","0.4","0.61","0.8","1"]

rows40 = list(csv.DictReader((NEW/"selection/approved_40_rows.csv").open()))
ev  = {(r["model"], r["category_ids"]): r for r in csv.DictReader((NEW/"analysis/stage7_evaluation_results.csv").open())}
tk  = {(r["model"], r["category_ids"]): r for r in csv.DictReader((NEW/"token_counts/stage8_token_reduction.csv").open())}
assert len(rows40)==40 and len(ev)==32 and len(tk)==32

out=[]
for h in rows40:
    k=(h["model"], h["category_ids"])
    e, t = ev[k], tk[k]
    pe, ae = float(h["predicted_error"]), float(e["actual_error_pp"])
    pt, at = float(h["predicted_token_reduction_percent"]), float(t["actual_token_reduction_percent"])
    cv = float(h["constraint_value"])
    if h["algorithm"]=="TMEB":
        sat = ae <= cv;  slack = cv - ae            # budget headroom, negative = violation
    else:
        sat = at >= cv;  slack = at - cv            # target surplus, negative = shortfall
    out.append(dict(
        row_id=h["row_id"], model=h["model"], model_short=SH[h["model"]], algorithm=h["algorithm"],
        beta=h["beta"], constraint_type=h["constraint_type"], constraint_value=h["constraint_value"],
        category_ids=h["category_ids"], cardinality=h["cardinality"],
        combination_id=e["combination_id"],
        predicted_error_pp=round(pe,4), actual_error_pp=round(ae,4),
        error_difference_pp=round(ae-pe,4), abs_error_difference_pp=round(abs(ae-pe),4),
        correct_of_56=e["correct_of_56"],
        predicted_token_reduction_percent=round(pt,4), actual_token_reduction_percent=round(at,4),
        token_difference_pp=round(at-pt,4), abs_token_difference_pp=round(abs(at-pt),4),
        constraint_satisfied=("yes" if sat else "no"), slack_pp=round(slack,4)))

with (NEW/"analysis/model_specific_prediction_vs_actual.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)

def mean(v): return sum(v)/len(v) if v else float("nan")

print("="*150)
print("ALL 40 ORIGINAL HEURISTIC SELECTIONS vs EMPIRICAL RESULT")
print("="*150)
print("%-18s %-5s %-5s %-9s %-24s %10s %10s %8s %10s %10s %s"%(
    "ROW","ALGO","BETA","BUDGET","CATEGORIES","PRED_ERR","ACT_ERR","DIFF","PRED_TOK%","ACT_TOK%","SATISFIED"))
for m in MODELS:
    for r in [x for x in out if x["model"]==m]:
        unit = "pp" if r["algorithm"]=="TMEB" else "%"
        print("%-18s %-5s %-5s %-9s %-24s %10.4f %10.4f %+8.2f %10.2f %10.2f  %s"%(
            r["row_id"],r["algorithm"],r["beta"],r["constraint_value"]+unit,r["category_ids"],
            r["predicted_error_pp"],r["actual_error_pp"],r["error_difference_pp"],
            r["predicted_token_reduction_percent"],r["actual_token_reduction_percent"],
            r["constraint_satisfied"].upper()))
    print("-"*150)

# ---------------- TMEB ----------------
tm=[r for r in out if r["algorithm"]=="TMEB"]
with (NEW/"analysis/tmeb_empirical_validation.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(tm[0].keys())); w.writeheader(); w.writerows(tm)
print()
print("="*100); print("TMEB VALIDATION   (feasible iff E_actual <= E_budget)"); print("="*100)
print("%-8s %8s %10s %10s %14s %12s %14s"%("MODEL","TESTED","SATISFIED","VIOLATED","SAT_RATE","MEAN|dE|","MAX_VIOLATION"))
for m in MODELS+["ALL"]:
    s=tm if m=="ALL" else [r for r in tm if r["model"]==m]
    ok=sum(1 for r in s if r["constraint_satisfied"]=="yes"); v=len(s)-ok
    mv=max([-r["slack_pp"] for r in s if r["constraint_satisfied"]=="no"], default=0.0)
    print("%-8s %8d %10d %10d %13.1f%% %12.4f %14.4f"%(
        (SH.get(m,m)),len(s),ok,v,100*ok/len(s),mean([r["abs_error_difference_pp"] for r in s]),mv))
print()
print("TMEB by beta:")
print("%-8s %-6s %8s %10s %10s %12s %14s"%("MODEL","BETA","TESTED","SATISFIED","VIOLATED","MEAN|dE|","MAX_VIOL"))
for m in MODELS:
    for b in BETAS:
        s=[r for r in tm if r["model"]==m and r["beta"]==b]
        if not s: continue
        ok=sum(1 for r in s if r["constraint_satisfied"]=="yes")
        mv=max([-r["slack_pp"] for r in s if r["constraint_satisfied"]=="no"], default=0.0)
        print("%-8s %-6s %8d %10d %10d %12.4f %14.4f"%(SH[m],b,len(s),ok,len(s)-ok,
              mean([r["abs_error_difference_pp"] for r in s]),mv))

# ---------------- EMTT ----------------
em=[r for r in out if r["algorithm"]=="EMTT"]
with (NEW/"analysis/emtt_empirical_validation.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(em[0].keys())); w.writeheader(); w.writerows(em)
print()
print("="*100); print("EMTT VALIDATION   (satisfied iff T_actual >= T_target)"); print("="*100)
print("%-8s %8s %10s %10s %14s %14s %14s"%("MODEL","TESTED","SATISFIED","MISSED","SAT_RATE","MEAN|dT|","MAX_SHORTFALL"))
for m in MODELS+["ALL"]:
    s=em if m=="ALL" else [r for r in em if r["model"]==m]
    ok=sum(1 for r in s if r["constraint_satisfied"]=="yes")
    sf=max([-r["slack_pp"] for r in s if r["constraint_satisfied"]=="no"], default=0.0)
    print("%-8s %8d %10d %10d %13.1f%% %14.4f %14.4f"%(
        SH.get(m,m),len(s),ok,len(s)-ok,100*ok/len(s),
        mean([r["abs_token_difference_pp"] for r in s]),sf))
print()
print("EMTT by beta:")
print("%-8s %-6s %8s %10s %8s %12s %14s"%("MODEL","BETA","TESTED","SATISFIED","MISSED","MEAN|dT|","MAX_SHORT"))
for m in MODELS:
    for b in BETAS:
        s=[r for r in em if r["model"]==m and r["beta"]==b]
        if not s: continue
        ok=sum(1 for r in s if r["constraint_satisfied"]=="yes")
        sf=max([-r["slack_pp"] for r in s if r["constraint_satisfied"]=="no"], default=0.0)
        print("%-8s %-6s %8d %10d %8d %12.4f %14.4f"%(SH[m],b,len(s),ok,len(s)-ok,
              mean([r["abs_token_difference_pp"] for r in s]),sf))
print()
print("wrote analysis/model_specific_prediction_vs_actual.csv (40), tmeb_empirical_validation.csv (%d), emtt_empirical_validation.csv (%d)"%(len(tm),len(em)))
