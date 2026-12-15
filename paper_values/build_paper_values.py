#!/usr/bin/env python3
"""Derive the tables and figure data of the paper from the stored runs. No model is called.

Run from the repository root:  python paper_values/build_paper_values.py

Everything written here is computed from files elsewhere in the repository; nothing outside paper_values/ is
changed. README.md in this folder explains the conventions; in short:

Table 4, common-solved set
    Qwen: run 1 (the five stored runs are identical). GLM: runs 2 to 5 (identical). Claude and GPT: the mean
    over the ten stored runs, rounded half up to a whole problem. Own solved sets: the single stored run.

Selections (Figures 3 and 4, Table 6)
    Common-solved set: the heuristics of optimization/common95/scripts/run_heuristics_bench95.py, unchanged, on
    the Table 4 error rates. Where the selection that was stored and executed is as good as the one the heuristic
    returns on these rates (same token reduction within the budget for TMEB, same predicted error at the target
    for EMTT), the stored selection is kept. Own solved sets: the stored selections.
    At beta = 0 the predicted error of a set is the error of its most damaging member. Under EMTT, where that
    member alone reaches the token target, it is reported alone.
    A selection of one strategy carries its Table 4 value; a selection of several strategies carries the error
    measured when that set was executed.
"""
import csv
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "paper_values")
FAMS = ["qwen", "claude", "gpt", "glm"]
LABEL = {"qwen": "Qwen3-Coder-Next", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini", "glm": "GLM-4.5-Air"}
FAMN = {"qwen": "qwen205", "claude": "claude309", "gpt": "gpt200", "glm": "glm161"}
N_OWN = {"qwen": 205, "claude": 309, "gpt": 200, "glm": 161}
N_COM = 95
NAME = {"01": "Imports", "02": "Globals", "03": "Signatures", "04": "Conditionals", "05": "Loops", "06": "I/O",
        "07": "Control", "08": "Operations", "09": "Comments", "10": "Blanks", "11": "Whitespace"}
IDS = sorted(NAME)
SOURCE_COM = {"qwen": "run 1 (five identical runs)", "glm": "runs 2 to 5 (identical)",
              "claude": "mean of ten runs, rounded half up", "gpt": "mean of ten runs, rounded half up"}
EPS = 1e-7
SETPAT = re.compile(r"^\d\d(\+\d\d)*$")


def p(*parts):
    return os.path.join(ROOT, *parts)


def read(*parts):
    with open(p(*parts), newline="") as fh:
        return list(csv.DictReader(fh))


def write(name, rows, cols=None):
    cols = cols or list(rows[0].keys())
    with open(os.path.join(OUT, name), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)


def names(ids):
    return " + ".join(NAME[i] for i in ids) if ids else "(none)"


# ---------------------------------------------------------------------------------------------------------
# Table 4
# ---------------------------------------------------------------------------------------------------------
INST_COM = json.load(open(p("optimization", "common95", "inputs", "instance_data.json")))
INST_OWN = json.load(open(p("optimization", "per_model", "inputs", "instance_data.json")))
WHOLE = json.loads(json.dumps(INST_COM))      # deep copy; the error rates are replaced below

tok_com = {(r["model_family"], "%02d" % int(r["category_number"])): float(r["token_reduction_percent"])
           for r in read("ablation", "common95", "execution_run1", "results", "token_reduction_vs_error.csv")}
own_rows = {(r["model_family"], "%02d" % int(r["category_number"])): r
            for r in read("ablation", "per_model", "combined", "per_model_category_summary.csv")}

table4 = []
E_COM, E_OWN, T_COM, T_OWN, C_COM, C_OWN = {}, {}, {}, {}, {}, {}
for fam in FAMS:
    for c in WHOLE[fam]["categories"]:
        sid = c["id"]
        mean = float(c["correct_mean"])
        whole = int(mean + 0.5)
        if fam in ("qwen", "glm"):
            assert abs(mean - whole) < 1e-9, (fam, sid, mean)
        c["stored_e"] = c["e"]
        c["e"] = 100.0 * (N_COM - whole) / N_COM
        o = own_rows[(fam, sid)]
        n_own, c_own = int(o["tasks"]), int(o["correct"])
        assert n_own == N_OWN[fam]
        E_COM[(fam, sid)], C_COM[(fam, sid)], T_COM[(fam, sid)] = c["e"], whole, 100.0 * c["t"] / WHOLE[fam]["baseline_tokens"]
        E_OWN[(fam, sid)], C_OWN[(fam, sid)] = 100.0 * (n_own - c_own) / n_own, c_own
        oc = next(x for x in INST_OWN[fam]["categories"] if x["id"] == sid)
        T_OWN[(fam, sid)] = 100.0 * oc["t"] / INST_OWN[fam]["baseline_tokens"]
        table4.append({
            "model": LABEL[fam], "strategy": NAME[sid],
            "err_com_percent": "%.2f" % c["e"], "err_own_percent": "%.2f" % E_OWN[(fam, sid)],
            "tok_com_percent": "%.2f" % tok_com[(fam, sid)], "tok_own_percent": "%.2f" % float(o["token_reduction_percent"]),
            "correct_com_of_95": whole, "correct_own": c_own, "problems_own": n_own,
            "source_com": SOURCE_COM[fam], "stored_correct_com": ("%.1f" % mean).rstrip("0").rstrip("."),
            "stored_err_com_percent": "%.2f" % c["stored_e"], "source_own": "run 1",
        })
write("table4_single_strategy.csv", table4)
write("table4_baseline_tokens.csv", [
    {"model": LABEL[f], "problems_com": N_COM, "baseline_tokens_com": INST_COM[f]["baseline_tokens"],
     "correct_com_of_1045": sum(C_COM[(f, i)] for i in IDS),
     "aggregate_err_com_percent": "%.2f" % (sum(E_COM[(f, i)] for i in IDS) / 11),
     "problems_own": N_OWN[f], "baseline_tokens_own": INST_OWN[f]["baseline_tokens"],
     "correct_own": sum(C_OWN[(f, i)] for i in IDS),
     "aggregate_err_own_percent": "%.2f" % (sum(E_OWN[(f, i)] for i in IDS) / 11)} for f in FAMS])


# ---------------------------------------------------------------------------------------------------------
# Selections
# ---------------------------------------------------------------------------------------------------------
def e_beta(evals, beta):
    return 0.0 if not evals else (1 - beta) * max(evals) + beta * sum(evals)


# the heuristic code of the release, loaded unchanged, on the Table 4 error rates
_src = open(p("optimization", "common95", "scripts", "run_heuristics_bench95.py")).read()
_ns = {"INST": WHOLE}
exec(_src[_src.index("EPS = 1e-9"):_src.index("def fmt(ids)")], _ns)
Instance, BETAS, BUDGETS_COM, TARGETS_COM = _ns["Instance"], _ns["BETAS"], _ns["BUDGETS"], _ns["TARGETS"]

# measured error and token reduction of every executed set, common-solved set
meas_com, mtok_com = {}, {}
for r in read("empirical_validation", "common95", "results_asrun", "empirical_error_per_subset.csv"):
    meas_com[(r["Model"], tuple(r["Subset"].replace("sub-", "").split("-")))] = (float(r["Empirical error (pp)"]), r["Correct/95"])
for fam in FAMS:
    for prob in ("tmeb", "emtt"):
        for r in read("empirical_validation", "common95", "results_asrun", "%s_final_results_%s.csv" % (fam, prob)):
            if SETPAT.match(r["Categories"] or ""):
                mtok_com[(fam, tuple(r["Categories"].split("+")))] = float(r["Empirical Token %"])


def stored_rows(fam, prob, own):
    parts = (["empirical_validation", "per_model", FAMN[fam]] if own else ["empirical_validation", "common95"])
    out = {}
    for r in read(*parts, "results", "%s_final_results_%s.csv" % (fam, prob.lower())):
        key = r.get("Error budget (pp)") or r.get("Token target (%)")
        ids = tuple(r["Categories"].split("+")) if SETPAT.match(r["Categories"] or "") else ()
        out[(float(r["beta"]), float(key))] = (ids, r)
    return out


def reduce_beta0(ids, errs, toks, target):
    """EMTT at beta = 0: the most damaging member alone, if it reaches the target."""
    top = max(ids, key=lambda i: errs[i])
    return (top,) if toks[top] >= target - EPS else ids


def record(setname, fam, prob, beta, level, ids, pred, meas, ptok, mtok, correct, source, note):
    met = (meas <= level + EPS) if prob == "TMEB" else (mtok >= level - EPS)
    return {"set": setname, "model": LABEL[fam], "problem": prob, "beta": "%g" % beta,
            "budget_or_target": "%g" % level, "strategies": "+".join(ids) or "(none)", "strategy_names": names(ids),
            "n_strategies": len(ids), "predicted_error": "%.4f" % pred, "measured_error": "%.4f" % meas,
            "measured_minus_predicted": "%.4f" % (meas - pred), "correct": correct,
            "predicted_token_percent": "%.4f" % ptok, "measured_token_percent": "%.4f" % mtok,
            "constraint_met": "yes" if met else "no", "measured_source": source, "note": note}


sel_com, sel_own = [], []
for fam in FAMS:
    I = Instance(fam)
    errs = {i: E_COM[(fam, i)] for i in IDS}
    toks = {i: T_COM[(fam, i)] for i in IDS}
    for prob, grid in (("TMEB", BUDGETS_COM), ("EMTT", TARGETS_COM)):
        old = stored_rows(fam, prob, own=False)
        for b in BETAS:
            for g in grid:
                heur = tuple(I.tmeb(b, g) if prob == "TMEB" else I.emtt2(b, I.base * g / 100.0))
                st = old[(b, g)][0]
                ids, note = heur, ""
                if st != heur:
                    e_st, e_h = e_beta([errs[i] for i in st], b), e_beta([errs[i] for i in heur], b)
                    t_st, t_h = sum(toks[i] for i in st), sum(toks[i] for i in heur)
                    if prob == "TMEB":
                        same = e_st <= g + EPS and abs(t_st - t_h) < 1e-6
                    else:
                        same = t_st >= g - EPS and abs(e_st - e_h) < 1e-6
                    if same:
                        ids, note = st, "stored selection kept (ties with %s)" % ("+".join(heur) or "(none)")
                    else:
                        note = "differs from the stored selection %s" % ("+".join(st) or "(none)")
                if prob == "EMTT" and b == 0 and len(ids) > 1:
                    red = reduce_beta0(ids, errs, toks, g)
                    if red != ids:
                        note = "beta 0: %s reported as its most damaging member" % "+".join(ids)
                        ids = red
                pred, ptok = e_beta([errs[i] for i in ids], b), sum(toks[i] for i in ids)
                if not ids:
                    meas, mtok, corr, src = 0.0, 0.0, "95/95", "no strategy removed (baseline)"
                elif len(ids) == 1:
                    meas, mtok, corr, src = errs[ids[0]], ptok, "%d/95" % C_COM[(fam, ids[0])], "Table 4 value"
                else:
                    meas, corr = meas_com[(fam, ids)]
                    mtok, src = mtok_com[(fam, ids)], "executed set"
                sel_com.append(record("common-solved", fam, prob, b, g, ids, pred, meas, ptok, mtok, corr, src, note))

    errs = {i: E_OWN[(fam, i)] for i in IDS}
    toks = {i: T_OWN[(fam, i)] for i in IDS}
    for prob in ("TMEB", "EMTT"):
        old = stored_rows(fam, prob, own=True)
        for (b, g) in sorted(old):
            ids, r = old[(b, g)]
            note = ""
            if prob == "EMTT" and b == 0 and len(ids) > 1:
                red = reduce_beta0(ids, errs, toks, g)
                if red != ids:
                    note = "beta 0: %s reported as its most damaging member" % "+".join(ids)
                    ids = red
            pred, ptok = e_beta([errs[i] for i in ids], b), sum(toks[i] for i in ids)
            if not ids:
                meas, mtok, corr, src = 0.0, 0.0, "%d/%d" % (N_OWN[fam], N_OWN[fam]), "no strategy removed (baseline)"
            elif len(ids) == 1:
                meas, mtok, src = errs[ids[0]], ptok, "Table 4 value"
                corr = "%d/%d" % (C_OWN[(fam, ids[0])], N_OWN[fam])
            else:
                meas, mtok, src = float(r["Empirical Error"]), float(r["Empirical Token %"]), "executed set"
                corr = r["Correct/%d" % N_OWN[fam]]
                assert abs(pred - float(r["Predicted Error"])) < 1e-3, (fam, prob, b, g)
            sel_own.append(record("own-solved", fam, prob, b, g, ids, pred, meas, ptok, mtok, corr, src, note))

write("selections_common_solved.csv", sel_com)
write("selections_own_solved.csv", sel_own)

# ---------------------------------------------------------------------------------------------------------
# Table 6
# ---------------------------------------------------------------------------------------------------------
table6 = []
for fam in FAMS:
    for prob in ("TMEB", "EMTT"):
        row = {"model": LABEL[fam], "problem": prob}
        for tag, sel in (("com", sel_com), ("own", sel_own)):
            rs = [r for r in sel if r["model"] == LABEL[fam] and r["problem"] == prob]
            d = [float(r["measured_minus_predicted"]) for r in rs]
            dev = [abs(float(r["measured_token_percent"]) - float(r["predicted_token_percent"])) for r in rs]
            row["met_" + tag] = "%d/%d" % (sum(1 for r in rs if r["constraint_met"] == "yes"), len(rs))
            row["mean_diff_" + tag] = "%+.2f" % (sum(d) / len(d))
            row["mean_abs_diff_" + tag] = "%.2f" % (sum(abs(x) for x in d) / len(d))
            row["max_dev_" + tag] = "%.2f" % max(dev)
        table6.append(row)
write("table6_empirical_validation.csv", table6)

# ---------------------------------------------------------------------------------------------------------
# Table 5 (from the stored MILP comparison)
# ---------------------------------------------------------------------------------------------------------
milp = {"com": json.load(open(p("optimization", "common95", "milp", "milp_summary.json"))),
        "own": json.load(open(p("optimization", "per_model", "milp", "milp_summary.json")))}
table5 = []
tot = {}
for fam in FAMS:
    row = {"model": LABEL[fam]}
    for prob in ("tmeb", "emtt"):
        for tag in ("com", "own"):
            m = milp[tag][fam][prob]
            row["%s_strict_%s" % (prob, tag)] = "%d/%d" % (m["strict"], m["n"])
            row["%s_tie_adjusted_%s" % (prob, tag)] = "%d/%d" % (m["tie"], m["n"])
            row["%s_multiple_optima_%s" % (prob, tag)] = m["multi_optima"]
            for k in ("strict", "tie", "n", "multi_optima"):
                tot[(prob, tag, k)] = tot.get((prob, tag, k), 0) + m[k]
    table5.append(row)
row = {"model": "All models"}
for prob in ("tmeb", "emtt"):
    for tag in ("com", "own"):
        row["%s_strict_%s" % (prob, tag)] = "%d/%d" % (tot[(prob, tag, "strict")], tot[(prob, tag, "n")])
        row["%s_tie_adjusted_%s" % (prob, tag)] = "%d/%d" % (tot[(prob, tag, "tie")], tot[(prob, tag, "n")])
        row["%s_multiple_optima_%s" % (prob, tag)] = tot[(prob, tag, "multi_optima")]
table5.append(row)
write("table5_heuristic_vs_milp.csv", table5)

# ---------------------------------------------------------------------------------------------------------
# Figures 3 and 4
# ---------------------------------------------------------------------------------------------------------
fig3, fig4 = [], []
for sel in (sel_com, sel_own):
    for r in sel:
        base = {"set": r["set"], "model": r["model"], "problem": r["problem"], "beta": r["beta"],
                "budget_or_target": r["budget_or_target"]}
        fig3.append(dict(base, panel="a: token reduction (%)" if r["problem"] == "TMEB" else "b: predicted error (%)",
                         value=r["predicted_token_percent"] if r["problem"] == "TMEB" else r["predicted_error"],
                         strategies=r["strategy_names"]))
        fig4.append(dict(base, measured_minus_predicted=r["measured_minus_predicted"]))
write("figure3_selection_results.csv", fig3)
write("figure4_measured_minus_predicted.csv", fig4)

print("Table 4: %d rows; common-solved totals %s" % (len(table4), {f: sum(C_COM[(f, i)] for i in IDS) for f in FAMS}))
print("Table 6:")
for r in table6:
    print("  %-18s %s  com %s %s %s %s | own %s %s %s %s" % (
        r["model"], r["problem"], r["met_com"], r["mean_diff_com"], r["mean_abs_diff_com"], r["max_dev_com"],
        r["met_own"], r["mean_diff_own"], r["mean_abs_diff_own"], r["max_dev_own"]))
print("Table 5 (all models):", table5[-1])
