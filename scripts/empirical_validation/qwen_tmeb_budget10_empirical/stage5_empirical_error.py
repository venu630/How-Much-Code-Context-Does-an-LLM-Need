#!/usr/bin/env python3
"""
STAGE 5 -- empirical error per unique combination, mapped back to every beta.

Reads ONLY the frozen evaluation artefacts produced by the offline evaluator
(evaluated_outputs/qwen/<subset>/summary.json and results.jsonl). Nothing is
re-scored here; correct/56 is recounted from the per-task records and asserted
equal to the evaluator's own summary.

    E_empirical(S) = 100 * (1 - correct(S)/56)
    Error Difference = E_empirical - E_formula

Executed on oneai.ourcloud.ou.edu against the frozen evaluation artefacts.
"""
import csv, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
N_TASKS = 56

pred = list(csv.DictReader((ROOT / "qwen_tmeb_budget10_predictions.csv").open()))
assert len(pred) == 5, len(pred)

# ---- per-combination empirical outcome, recounted from the frozen records ----
emp = {}
for sub in sorted({"sub_" + r["Selected category IDs"].replace("+", "_") for r in pred}):
    d = ROOT / "evaluated_outputs/qwen" / sub
    summary = json.loads((d / "summary.json").read_text())
    recs = [json.loads(l) for l in (d / "results.jsonl").read_text().splitlines() if l.strip()]
    assert len(recs) == N_TASKS and len({r["task_id"] for r in recs}) == N_TASKS
    correct = sum(1 for r in recs if r["fully_correct"])
    assert all(r["total_tests"] == 5 for r in recs)
    assert all(r["evaluation_target"] == "original benchmark masked.py" for r in recs)
    assert correct == summary["fully_correct"] == summary["tasks"] - round(
        summary["ablation_error_percent"] * N_TASKS / 100.0)
    assert summary["tasks"] == N_TASKS
    emp[sub] = dict(correct=correct, e=100.0 * (1.0 - correct / N_TASKS),
                    failures=summary["failure_modes"],
                    extractor=summary["extractor"],
                    target=summary["evaluation_target"])

# ---- 5 rows, one per beta -----------------------------------------------------
out = ROOT / "qwen_tmeb_budget10_empirical_error.csv"
rows = []
for r in pred:
    sub = "sub_" + r["Selected category IDs"].replace("+", "_")
    e_f = float(r["Formula error (pp)"])
    e_e = emp[sub]["e"]
    rows.append(dict(beta=r["beta"], cats=r["Selected category IDs"], sub=sub,
                     names=r["Selected category names"],
                     e_f=e_f, correct=emp[sub]["correct"], e_e=e_e, diff=e_e - e_f))
assert len(rows) == 5

with out.open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["beta", "Categories", "Formula Error", "Correct/56",
                "Empirical Error", "Error Difference"])
    for r in rows:
        w.writerow([r["beta"], r["cats"], "%.4f" % r["e_f"], "%d/56" % r["correct"],
                    "%.4f" % r["e_e"], "%+.4f" % r["diff"]])

(ROOT / "audits" / "stage5_evaluation.json").write_text(json.dumps(dict(
    stage="STAGE 5 -- empirical error",
    evaluator="heuristic_empirical_validation_v1/scripts/evaluate_hev_v1.py -> "
              "common_solved_kit/scripts/evaluate_kit.py process_one (imported verbatim)",
    extractor=emp[rows[0]["sub"]]["extractor"],
    evaluation_target=emp[rows[0]["sub"]]["target"],
    responses_regenerated=False, model_calls=0,
    run_timeout_seconds=8, tests_per_task=5, pass_criterion="5 of 5",
    unique_combinations={k: dict(correct_of_56=v["correct"],
                                 empirical_error_pp=round(v["e"], 4),
                                 failure_modes=v["failures"]) for k, v in emp.items()},
    beta_rows=[dict(beta=r["beta"], categories=r["cats"],
                    formula_error_pp=round(r["e_f"], 4),
                    correct_of_56=r["correct"],
                    empirical_error_pp=round(r["e_e"], 4),
                    error_difference_pp=round(r["diff"], 4)) for r in rows],
    rows=5, result="PASS"), indent=2) + "\n")

print("%-9s %-14s %14s %11s %16s %17s" % (
    "beta", "Categories", "Formula Error", "Correct/56", "Empirical Error", "Error Difference"))
for r in rows:
    print("%-9s %-14s %11.4f pp %8d/56 %13.4f pp %14.4f pp" % (
        r["beta"], r["cats"], r["e_f"], r["correct"], r["e_e"], r["diff"]))
print("\nper unique combination:")
for k, v in emp.items():
    print("  %-18s correct=%d/56  E_empirical=%.4f pp  failures=%s" % (
        k, v["correct"], v["e"], {a: b for a, b in v["failures"].items() if b}))
print("\nwrote %s (5 rows)" % out)
