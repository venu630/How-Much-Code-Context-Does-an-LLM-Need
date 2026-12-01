#!/usr/bin/env python3
"""Derive the whole-number tables of the paper from the stored runs. No model is called.

Run from the repository root:  python paper_values/build_paper_values.py

Table 4 of the paper prints whole problems for every model. For Qwen and GLM the stored count is already a
whole number (Qwen run 1; GLM runs 2 to 5). For Claude and GPT the stored value is the mean over ten runs
(optimization/common95/inputs/instance_data.json, field correct_mean); this script rounds that mean half up
to a whole problem and recomputes the error rate from it. It then repeats the common-solved-set selection with
these error rates, using the heuristic code of optimization/common95/scripts/run_heuristics_bench95.py
unchanged, and attaches to every selection the error measured when that strategy set was executed
(empirical_validation/common95/results_asrun/). A selection of one strategy takes the Table 4 value, as in
empirical_validation/common95/results/. A set that was never executed is marked "not executed" and gets no
measured value.

Nothing under ablation/, optimization/ or empirical_validation/ is read for writing; all outputs go to
paper_values/.
"""
import csv
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "paper_values")
FAMS = ["qwen", "claude", "gpt", "glm"]
N = 95
PAPER_NAME = {"01": "Imports", "02": "Globals", "03": "Signatures", "04": "Conditionals", "05": "Loops", "06": "I/O",
              "07": "Control", "08": "Operations", "09": "Comments", "10": "Blanks", "11": "Whitespace"}
SOURCE = {"qwen": "run 1 (five identical runs)", "glm": "runs 2 to 5 (identical)",
          "claude": "mean of ten runs, rounded half up", "gpt": "mean of ten runs, rounded half up"}

# ---- the heuristic code of the release, loaded unchanged --------------------------------------------------
INST = json.load(open(os.path.join(ROOT, "optimization/common95/inputs/instance_data.json")))
src = open(os.path.join(ROOT, "optimization/common95/scripts/run_heuristics_bench95.py")).read()
body = src[src.index("EPS = 1e-9"):src.index("def fmt(ids)")]
WHOLE = json.loads(json.dumps(INST))          # deep copy; e_i replaced below
ns = {"INST": WHOLE}
exec(body, ns)
Instance, BETAS, BUDGETS, TARGETS, EPS = ns["Instance"], ns["BETAS"], ns["BUDGETS"], ns["TARGETS"], ns["EPS"]

# ---- Table 4 ---------------------------------------------------------------------------------------------
# Token shares as stored (three decimals) in the run-1 summary; token counts do not depend on the run.
TOK = {}
for r in csv.DictReader(open(os.path.join(ROOT, "ablation/common95/execution_run1/results/token_reduction_vs_error.csv"))):
    TOK[(r["model_family"], "%02d" % int(r["category_number"]))] = float(r["token_reduction_percent"])
table4 = []
for fam in FAMS:
    for c in WHOLE[fam]["categories"]:
        mean = float(c["correct_mean"])
        whole = int(mean + 0.5)
        if fam in ("qwen", "glm"):
            assert abs(mean - whole) < 1e-9, (fam, c["id"], mean)
        c["stored_e"] = c["e"]
        c["correct_whole"] = whole
        c["e"] = 100.0 * (N - whole) / N
        table4.append({"model": fam, "strategy": c["id"], "paper_name": PAPER_NAME[c["id"]], "correct_of_95": whole,
                       "error_percent": "%.2f" % c["e"], "token_share_percent": "%.2f" % TOK[(fam, c["id"])],
                       "source": SOURCE[fam], "stored_correct": ("%.1f" % mean).rstrip("0").rstrip("."),
                       "stored_error_percent": "%.2f" % c["stored_e"], "runs": len(c.get("correct_runs", [])) or ""})


def write(name, rows, cols=None):
    cols = cols or list(rows[0].keys())
    with open(os.path.join(OUT, name), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)


write("table4_common95.csv", table4)
totals = [{"model": fam, "correct_of_1045": sum(r["correct_of_95"] for r in table4 if r["model"] == fam),
           "error_percent": "%.2f" % (100 - 100 * sum(r["correct_of_95"] for r in table4 if r["model"] == fam) / (11 * N)),
           "baseline_tokens": WHOLE[fam]["baseline_tokens"], "source": SOURCE[fam]} for fam in FAMS]
write("table4_common95_totals.csv", totals)

# ---- Table 5 (already whole numbers; reformatted only) ------------------------------------------------------
t5 = []
for r in csv.DictReader(open(os.path.join(ROOT, "ablation/per_model/combined/per_model_category_summary.csv"))):
    sid = "%02d" % int(r["category_number"])
    t5.append({"model": r["model_family"], "strategy": sid, "paper_name": PAPER_NAME[sid], "problems": r["tasks"],
               "correct": r["correct"], "error_percent": r["ablation_error_percent"],
               "token_share_percent": r["token_reduction_percent"], "source": "run 1"})
write("table5_own_solved.csv", t5)

# ---- measured values of executed sets -----------------------------------------------------------------------
measured, tokens = {}, {}
for r in csv.DictReader(open(os.path.join(ROOT, "empirical_validation/common95/results_asrun/empirical_error_per_subset.csv"))):
    ids = tuple(r["Subset"].replace("sub-", "").split("-"))
    measured[(r["Model"], ids)] = (float(r["Empirical error (pp)"]), r["Correct/95"])
for fam in FAMS:
    for prob in ("tmeb", "emtt"):
        p = os.path.join(ROOT, "empirical_validation/common95/results_asrun/%s_final_results_%s.csv" % (fam, prob))
        for r in csv.DictReader(open(p)):
            if r["Categories"] and re.match(r"^\d\d(\+\d\d)*$", r["Categories"]):
                tokens[(fam, tuple(r["Categories"].split("+")))] = float(r["Empirical Token %"])


def stored(fam, prob):
    p = os.path.join(ROOT, "empirical_validation/common95/results/%s_final_results_%s.csv" % (fam, prob))
    out = {}
    for r in csv.DictReader(open(p)):
        key = r.get("Error budget (pp)") or r.get("Token target (%)")
        out[(float(r["beta"]), float(key))] = r
    return out


rows, summary, changed = [], [], []
for fam in FAMS:
    I = Instance(fam)
    whole = {c["id"]: c for c in WHOLE[fam]["categories"]}
    for prob, grid in (("TMEB", BUDGETS), ("EMTT", TARGETS)):
        old = stored(fam, prob.lower())
        diffs, absdiffs, met, tokdev, n_missing = [], [], 0, [], 0
        for b in BETAS:
            for g in grid:
                S = I.tmeb(b, g) if prob == "TMEB" else I.emtt2(b, I.base * g / 100.0)
                ids = tuple(S)
                pred, tokpct = I.E(S, b), 100.0 * I.T(S) / I.base
                if not ids:
                    emp, corr, src_ = 0.0, "95/95", "empty selection (baseline)"
                elif len(ids) == 1:
                    emp, corr, src_ = whole[ids[0]]["e"], "%d/95" % whole[ids[0]]["correct_whole"], "Table 4 value"
                elif (fam, ids) in measured:
                    emp, corr = measured[(fam, ids)]
                    src_ = "executed set"
                else:
                    emp, corr, src_ = None, "", "not executed"
                    n_missing += 1
                etok = 0.0 if not ids else tokens.get((fam, ids))
                if prob == "TMEB":
                    ok = None if emp is None else emp <= g + EPS
                else:
                    ok = None if etok is None else etok >= g - EPS
                if emp is not None:
                    diffs.append(emp - pred)
                    absdiffs.append(abs(emp - pred))
                if etok is not None:
                    tokdev.append(abs(etok - tokpct))
                met += 1 if ok else 0
                o = old[(b, g)]
                oset = o["Categories"] if re.match(r"^\d\d(\+\d\d)*$", o["Categories"] or "") else ""
                row = {"model": fam, "problem": prob, "beta": "%g" % b,
                       "budget_or_target": "%g" % g, "strategies": "+".join(ids) or "(empty)",
                       "predicted_error": "%.4f" % pred, "measured_error": "" if emp is None else "%.4f" % emp,
                       "correct_of_95": corr, "measured_source": src_, "predicted_token_percent": "%.4f" % tokpct,
                       "measured_token_percent": "" if etok is None else "%.4f" % etok,
                       "constraint_met": "" if ok is None else ("yes" if ok else "no"),
                       "stored_strategies": oset or "(empty)", "stored_predicted_error": o["Predicted Error"],
                       "stored_measured_error": o["Empirical Error"],
                       "selection_changed": "yes" if "+".join(ids) != oset else "no"}
                rows.append(row)
                if row["selection_changed"] == "yes":
                    changed.append(row)
        n = len(grid) * len(BETAS)
        summary.append({"model": fam, "problem": prob, "configurations": n, "constraint_met": met,
                        "mean_diff": "%+.2f" % (sum(diffs) / len(diffs)), "mean_abs_diff": "%.2f" % (sum(absdiffs) / len(absdiffs)),
                        "max_token_deviation": "%.2f" % max(tokdev), "selections_not_executed": n_missing})
write("common95_selections_whole_number.csv", rows)
write("table8_common95_whole_number.csv", summary)
if changed:
    write("selections_changed_by_rounding.csv", changed)

print("Table 4 totals:", {t["model"]: t["correct_of_1045"] for t in totals})
for s in summary:
    print(s)
print("selections that differ from the stored (unrounded) ones:", len(changed))
for r in changed:
    print("  ", r["model"], r["problem"], "beta", r["beta"], "at", r["budget_or_target"], ":", r["stored_strategies"], "->",
          r["strategies"], "| measured", r["measured_error"] or "-", "(", r["measured_source"], ")")
