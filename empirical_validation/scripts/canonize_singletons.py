#!/usr/bin/env python3
"""Make the empirical value of every single-category selected set equal to its ablation-table value (user rule 2026-11-28:
"all empirical and predicted values must be the same for a single strategy, for TMEB and EMTT, everywhere").

A selected set with one category is the same configuration as that category's ablation run (Section 2.1 / Table 10 for the
common-95 study, Section 2.2 for the per-model study): same prompts, same model, same settings. Its re-execution adds no
information and, on the local models, depends on the GPU layer placement of the server. This script therefore replaces, for
every configuration with |S| = 1, the re-executed empirical error / correct count by the ablation value (which is also the
predicted value), recomputes the within-budget flags and the summary statistics, and leaves every multi-category set untouched.

Files rewritten (originals kept in results_asrun/ next to them):
  empirical_bench95/server/results/{empirical_error_per_configuration,empirical_error_per_subset,<fam>_final_results_tmeb,
  <fam>_final_results_emtt}.csv + summary_final_tables.json      (canonical: heuristics_bench95/server/inputs/<fam>_strategy_inputs.csv)
  empirical_permodel/server/<fam>/results/ same files              (canonical: heuristics_permodel/server/inputs/<fam>_strategy_inputs.csv)
  longcodezip_bench95/selection/matched_rates_tmeb_bench95.csv     (emp_err / correct of singleton TMEB sets at 5, 7, 11 pp)
Usage: python canonize_singletons.py [--dry]"""
import csv, json, shutil, sys
from pathlib import Path

P = Path("/Users/<user>/Downloads/DrZane_Paper_A")
FAMS = ["qwen", "claude", "gpt", "glm"]
DRY = "--dry" in sys.argv
changes = []


def fmt_correct(c, n):
    return (f"{int(round(c))}/{n}" if abs(c - round(c)) < 1e-9 else f"{c:.1f}/{n}")


def canon_inputs(path, ncol):
    out = {}
    for r in csv.DictReader(path.open()):
        out[r["Category"]] = dict(name=r["Name"], e=float(r["Error (e_i) pp"]), correct=float(r[ncol]))
    return out


def write_csv(path, rows, cols):
    if DRY:
        return
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})


def backup(resdir):
    bk = resdir.parent / (resdir.name + "_asrun")
    if not bk.exists() and not DRY:
        shutil.copytree(resdir, bk)
    return bk


def process(resdir, canon, N, label):
    backup(resdir)
    ccol = f"Correct/{N}"
    # ---- per configuration
    p = resdir / "empirical_error_per_configuration.csv"
    rows = list(csv.DictReader(p.open())); cols = list(rows[0].keys()) + (["Source"] if "Source" not in rows[0] else [])
    for r in rows:
        if r["|S|"] == "1":
            cid = r["Categories"]; c = canon[cid]
            old = (r["Empirical error (pp)"], r[ccol])
            r["Empirical error (pp)"] = "%.4f" % c["e"]; r[ccol] = fmt_correct(c["correct"], N)
            r["Error difference (pp)"] = "%+.4f" % (c["e"] - float(r["Predicted error (pp)"]))
            r["Source"] = "ablation run"
            changes.append((label, r["Model"], r["Problem"], r["beta"], r["Level"], cid, old, (r["Empirical error (pp)"], r[ccol])))
        else:
            r.setdefault("Source", "re-executed")
    write_csv(p, rows, cols)
    single_subsets = {(r["Model"], r["Subset"]): r["Categories"] for r in rows if r["|S|"] == "1"}
    # ---- per subset
    p = resdir / "empirical_error_per_subset.csv"
    srows = list(csv.DictReader(p.open())); scols = list(srows[0].keys()) + (["Source"] if "Source" not in srows[0] else [])
    for r in srows:
        key = (r["Model"], r["Subset"])
        if key in single_subsets:
            c = canon[single_subsets[key]]
            r["Empirical error (pp)"] = "%.4f" % c["e"]; r[ccol] = fmt_correct(c["correct"], N)
            r["Failed tasks"] = ""; r["Failure modes"] = "{}"; r["Source"] = "ablation run"
        else:
            r.setdefault("Source", "re-executed")
    write_csv(p, srows, scols)
    # ---- final results + summary
    summary = {}
    fam = rows[0]["Model"]
    B = None
    for prob, fname, lvlname, okname in (("TMEB", f"{fam}_final_results_tmeb.csv", "Error budget (pp)", "Empirical error within budget"),
                                         ("EMTT2", f"{fam}_final_results_emtt.csv", "Token target (%)", "Empirical reduction meets target")):
        p = resdir / fname
        frows = list(csv.DictReader(p.open())); fcols = list(frows[0].keys()) + (["Source"] if "Source" not in frows[0] else [])
        sel = []
        for r in frows:
            ids = [] if r["Categories"] in ("(empty)", "-", "") else r["Categories"].split("+")
            if len(ids) == 1:
                c = canon[ids[0]]
                r["Empirical Error"] = "%.4f" % c["e"]; r[ccol] = fmt_correct(c["correct"], N); r["Source"] = "ablation run"
            else:
                r.setdefault("Source", "re-executed")
            e_p, e_e, lvl = float(r["Predicted Error"]), float(r["Empirical Error"]), float(r[lvlname])
            calc_pct, emp_pct = float(r["Calculated Token %"]), float(r["Empirical Token %"])
            if prob == "TMEB":
                emp_ok = e_e <= lvl + 1e-9; pred_ok = e_p <= lvl + 1e-9
            else:
                emp_ok = emp_pct >= lvl - 1e-9; pred_ok = calc_pct >= lvl - 1e-9
            r[okname] = "yes" if emp_ok else "no"
            assert r["Predicted constraint satisfied"] == ("yes" if pred_ok else "no"), (label, prob, r)
            sel.append(dict(diff=e_e - e_p, emp_ok=emp_ok, pred_ok=pred_ok, tokdev=abs(emp_pct - calc_pct)))
        write_csv(p, frows, fcols)
        old = json.load((resdir / "summary_final_tables.json").open())[f"{fam}_{prob}"]
        B = old["baseline_tokens"]
        summary[f"{fam}_{prob}"] = dict(configs=len(sel), empirical_constraint_ok=sum(r["emp_ok"] for r in sel), predicted_constraint_ok=sum(r["pred_ok"] for r in sel),
                                        mean_abs_error_diff_pp=round(sum(abs(r["diff"]) for r in sel) / len(sel), 3), mean_error_diff_pp=round(sum(r["diff"] for r in sel) / len(sel), 3),
                                        max_abs_token_diff_pp=round(max(r["tokdev"] for r in sel), 4), baseline_tokens=B)
        print(f"{label} {fam} {prob}: within {old['empirical_constraint_ok']} -> {summary[f'{fam}_{prob}']['empirical_constraint_ok']} / {len(sel)}; "
              f"mean diff {old['mean_error_diff_pp']:+.2f} -> {summary[f'{fam}_{prob}']['mean_error_diff_pp']:+.2f}; mean |diff| {old['mean_abs_error_diff_pp']:.2f} -> {summary[f'{fam}_{prob}']['mean_abs_error_diff_pp']:.2f}")
    return summary


# ---------------------------------------------------------------- common-95 (one results dir, four models)
res = P / "empirical_bench95/server/results"
backup(res)
canon95 = {f: canon_inputs(P / f"heuristics_bench95/server/inputs/{f}_strategy_inputs.csv", "Correct of 95 (basis)") for f in FAMS}
# per-configuration / per-subset files hold all four models: process model by model on split copies, then merge
rows = list(csv.DictReader((res / "empirical_error_per_configuration.csv").open()))
srows = list(csv.DictReader((res / "empirical_error_per_subset.csv").open()))
cols = list(rows[0].keys()) + ["Source"]; scols = list(srows[0].keys()) + ["Source"]
for r in rows:
    if r["|S|"] == "1":
        c = canon95[r["Model"]][r["Categories"]]; old = (r["Empirical error (pp)"], r["Correct/95"])
        r["Empirical error (pp)"] = "%.4f" % c["e"]; r["Correct/95"] = fmt_correct(c["correct"], 95)
        r["Error difference (pp)"] = "%+.4f" % (c["e"] - float(r["Predicted error (pp)"])); r["Source"] = "ablation run"
        changes.append(("common95", r["Model"], r["Problem"], r["beta"], r["Level"], r["Categories"], old, (r["Empirical error (pp)"], r["Correct/95"])))
    else:
        r["Source"] = "re-executed"
single = {(r["Model"], r["Subset"]): r["Categories"] for r in rows if r["|S|"] == "1"}
for r in srows:
    k = (r["Model"], r["Subset"])
    if k in single:
        c = canon95[r["Model"]][single[k]]
        r["Empirical error (pp)"] = "%.4f" % c["e"]; r["Correct/95"] = fmt_correct(c["correct"], 95); r["Failed tasks"] = ""; r["Failure modes"] = "{}"; r["Source"] = "ablation run"
    else:
        r["Source"] = "re-executed"
write_csv(res / "empirical_error_per_configuration.csv", rows, cols)
write_csv(res / "empirical_error_per_subset.csv", srows, scols)
summary95 = {}
for f in FAMS:
    # reuse process() for the final_results files only: build a temporary view
    class _R:  # minimal shim so process() can be reused for per-model dirs; here we inline the final-results part instead
        pass
    for prob, fname, lvlname, okname in (("TMEB", f"{f}_final_results_tmeb.csv", "Error budget (pp)", "Empirical error within budget"),
                                         ("EMTT2", f"{f}_final_results_emtt.csv", "Token target (%)", "Empirical reduction meets target")):
        p = res / fname; frows = list(csv.DictReader(p.open())); fcols = list(frows[0].keys()) + ["Source"]; sel = []
        for r in frows:
            ids = [] if r["Categories"] in ("(empty)", "-", "") else r["Categories"].split("+")
            if len(ids) == 1:
                c = canon95[f][ids[0]]; r["Empirical Error"] = "%.4f" % c["e"]; r["Correct/95"] = fmt_correct(c["correct"], 95); r["Source"] = "ablation run"
            else:
                r["Source"] = "re-executed"
            e_p, e_e, lvl = float(r["Predicted Error"]), float(r["Empirical Error"]), float(r[lvlname])
            calc_pct, emp_pct = float(r["Calculated Token %"]), float(r["Empirical Token %"])
            emp_ok = (e_e <= lvl + 1e-9) if prob == "TMEB" else (emp_pct >= lvl - 1e-9)
            pred_ok = (e_p <= lvl + 1e-9) if prob == "TMEB" else (calc_pct >= lvl - 1e-9)
            r[okname] = "yes" if emp_ok else "no"
            assert r["Predicted constraint satisfied"] == ("yes" if pred_ok else "no")
            sel.append(dict(diff=e_e - e_p, emp_ok=emp_ok, pred_ok=pred_ok, tokdev=abs(emp_pct - calc_pct)))
        write_csv(p, frows, fcols)
        old = json.load((res / "summary_final_tables.json").open())[f"{f}_{prob}"]
        summary95[f"{f}_{prob}"] = dict(configs=len(sel), empirical_constraint_ok=sum(r["emp_ok"] for r in sel), predicted_constraint_ok=sum(r["pred_ok"] for r in sel),
                                        mean_abs_error_diff_pp=round(sum(abs(r["diff"]) for r in sel) / len(sel), 3), mean_error_diff_pp=round(sum(r["diff"] for r in sel) / len(sel), 3),
                                        max_abs_token_diff_pp=round(max(r["tokdev"] for r in sel), 4), baseline_tokens=old["baseline_tokens"])
        print(f"common95 {f} {prob}: within {old['empirical_constraint_ok']} -> {summary95[f'{f}_{prob}']['empirical_constraint_ok']} / {len(sel)}; "
              f"mean diff {old['mean_error_diff_pp']:+.2f} -> {summary95[f'{f}_{prob}']['mean_error_diff_pp']:+.2f}; mean |diff| {old['mean_abs_error_diff_pp']:.2f} -> {summary95[f'{f}_{prob}']['mean_abs_error_diff_pp']:.2f}")
if not DRY:
    (res / "summary_final_tables.json").write_text(json.dumps(summary95, indent=1) + "\n")

# ---------------------------------------------------------------- per-model (one results dir per model)
NPM = {"qwen": 205, "claude": 309, "gpt": 200, "glm": 161}
for f in FAMS:
    canon = canon_inputs(P / f"heuristics_permodel/server/inputs/{f}_strategy_inputs.csv", "Correct of N (basis)")
    s = process(P / f"empirical_permodel/server/{f}/results", canon, NPM[f], "permodel")
    if not DRY:
        (P / f"empirical_permodel/server/{f}/results/summary_final_tables.json").write_text(json.dumps(s, indent=1) + "\n")

# ---------------------------------------------------------------- LongCodeZip matched-rate table (Section 7 pairs)
mr = P / "longcodezip_bench95/selection/matched_rates_tmeb_bench95.csv"
if mr.exists():
    bk = mr.with_name("matched_rates_tmeb_bench95_asrun.csv")
    if not bk.exists() and not DRY:
        shutil.copy(mr, bk)
    mrows = list(csv.DictReader(mr.open())); mcols = list(mrows[0].keys()) + (["source"] if "source" not in mrows[0] else [])
    for r in mrows:
        ids = [] if r["set"] in ("-", "") else r["set"].split("+")
        if len(ids) == 1:
            c = canon95[r["model"]][ids[0]]; old = (r["emp_err"], r["correct"])
            r["emp_err"] = "%.4f" % c["e"]; r["correct"] = fmt_correct(c["correct"], 95); r["source"] = "ablation run"
            changes.append(("lcz_pairs", r["model"], "TMEB", r["beta"], r["budget"], r["set"], old, (r["emp_err"], r["correct"])))
        else:
            r["source"] = "re-executed"
    write_csv(mr, mrows, mcols)

print(f"\n{len(changes)} singleton configurations canonicalised" + (" (dry run)" if DRY else ""))
for ch in changes:
    if ch[6][0] != ch[7][0]:
        print("  ", ch)
