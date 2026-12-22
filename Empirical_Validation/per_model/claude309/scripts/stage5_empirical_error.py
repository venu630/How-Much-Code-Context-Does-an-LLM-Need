#!/usr/bin/env python3
# PORTED 2026-11-21 for empirical_bench_claude309_v1 (per-model empirical validation, claude N=309) from <SERVER_ROOT>/empirical_bench95_v1/scripts/stage5_empirical_error.py; substitutions in PORT_LOG.json.
"""STAGE 5 -- empirical error per distinct set and model, mapped back to every configuration. Reads only the frozen
evaluation artefacts; correct/309 is recounted from the per-task records and asserted equal to the evaluator's summary.
E_empirical(S) = 100*(1-correct(S)/309). Empty selections are the unablated prompt (Section 2.2 basis: 309/309), error 0."""
import csv, json
from pathlib import Path
NEW = Path("<SERVER_ROOT>/empirical_bench_claude309_v1"); N = 309
conf = list(csv.DictReader((NEW / "selection/configurations.csv").open())); ms = json.loads((NEW / "selection/model_subsets.json").read_text())
assert len(conf) == 50
emp = {}
for fam, subs in ms.items():
    for sub in subs:
        d = NEW / "evaluation" / fam / sub; summary = json.loads((d / "summary.json").read_text())
        recs = [json.loads(l) for l in (d / "results.jsonl").read_text().splitlines() if l.strip()]
        assert len(recs) == N and len({r["task_id"] for r in recs}) == N, (fam, sub)
        assert all(r["total_tests"] == 200 and r["evaluation_target"] == "original benchmark masked.py" and r["ablation_variant"] == sub for r in recs), (fam, sub)
        correct = sum(1 for r in recs if r["fully_correct"]); assert correct == summary["fully_correct"], (fam, sub)
        fm = {}
        for r in recs:
            if not r["fully_correct"]: fm[r.get("failure_classification") or "unknown"] = fm.get(r.get("failure_classification") or "unknown", 0) + 1
        emp[(fam, sub)] = dict(correct=correct, e=100.0 * (1 - correct / N), failures=fm, failed=sorted(r["task_id"] for r in recs if not r["fully_correct"]))
rows = []
for c in conf:
    fam, sub = c["model_family"], c["subset_id"]; e_p = float(c["predicted_error_pp"])
    if sub == "(empty)": correct, e_e = N, 0.0
    else: correct, e_e = emp[(fam, sub)]["correct"], emp[(fam, sub)]["e"]
    rows.append(dict(model_family=fam, problem=c["problem"], beta=c["beta"], level=c["level"], level_unit=c["level_unit"], subset_id=sub, categories=c["categories"], names=c["names"],
                     size=c["size"], predicted_error_pp=e_p, correct=correct, empirical_error_pp=e_e, diff=e_e - e_p))
(NEW / "results").mkdir(exist_ok=True)
with (NEW / "results/empirical_error_per_configuration.csv").open("w", newline="") as f:
    w = csv.writer(f); w.writerow(["Model", "Problem", "beta", "Level", "Level unit", "Subset", "Categories", "Names", "|S|", "Predicted error (pp)", "Correct/309", "Empirical error (pp)", "Error difference (pp)"])
    for r in rows: w.writerow([r["model_family"], r["problem"], r["beta"], r["level"], r["level_unit"], r["subset_id"], r["categories"], r["names"], r["size"], "%.4f" % r["predicted_error_pp"], "%d/309" % r["correct"], "%.4f" % r["empirical_error_pp"], "%+.4f" % r["diff"]])
with (NEW / "results/empirical_error_per_subset.csv").open("w", newline="") as f:
    w = csv.writer(f); w.writerow(["Model", "Subset", "Correct/309", "Empirical error (pp)", "Failed tasks", "Failure modes"])
    for (fam, sub), v in sorted(emp.items()): w.writerow([fam, sub, "%d/309" % v["correct"], "%.4f" % v["e"], " ".join(v["failed"]), json.dumps(v["failures"])])
(NEW / "audits/stage5_evaluation.json").write_text(json.dumps(dict(stage="STAGE 5 -- empirical error", responses_regenerated=False, model_calls=0, baseline_regenerated=False,
    run_timeout_seconds=8, tests_per_task=200, pass_criterion="200 of 200", sets={f"{fam}/{sub}": dict(correct_of_95=v["correct"], empirical_error_pp=round(v["e"], 4), failure_modes=v["failures"]) for (fam, sub), v in emp.items()},
    configuration_rows=len(rows), result="PASS"), indent=2) + "\n")
for fam in ms:
    sel = [r for r in rows if r["model_family"] == fam]
    print("== %s: %d sets; configs %d; mean |diff| %.2f pp; empirical within +-5 pp of predicted: %d/%d" % (fam, len(ms[fam]), len(sel), sum(abs(r["diff"]) for r in sel) / len(sel), sum(1 for r in sel if abs(r["diff"]) <= 5), len(sel)))
