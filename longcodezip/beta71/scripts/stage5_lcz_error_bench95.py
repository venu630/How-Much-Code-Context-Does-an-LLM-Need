#!/usr/bin/env python3
# PORTED 2026-11-27 for longcodezip_bench95_beta71_v1 (LongCodeZip vs TMEB at 71 pp across beta); experiment-name substitution only.
"""STAGE 5 (LongCodeZip vs TMEB, common-95) -- empirical error per (family, configuration) from the frozen evaluation artefacts only:
E(config) = 100 (1 - correct/95). Also per mask type and position bin. Writes results/lcz_error_per_configuration.csv,
results/lcz_error_by_mask_type.csv, audits/stage5_lcz.json. Nothing is re-scored; no model is called."""
import csv, glob, json, sys
from pathlib import Path
NEW = Path("<SERVER_ROOT>/longcodezip_bench95_beta71_v1"); N = 95
FAMS = [f for f in sys.argv[1:]] or ["qwen", "claude", "gpt", "glm"]
sel = list(csv.DictReader((NEW / "selection/lcz_configurations.csv").open()))
log = {}
for p in glob.glob(str(NEW / "compression/compression_log_*.jsonl")):
    for l in open(p):
        if l.strip(): d = json.loads(l); log[(d["config"], d["task_id"])] = d
rows, bym, audit = [], [], {}
for fam in FAMS:
    for s in [r for r in sel if r["family"] == fam]:
        cfg = s["config"]; d = NEW / "evaluation" / fam / cfg
        if not (d / "summary.json").exists(): print("missing evaluation", fam, cfg); continue
        summ = json.loads((d / "summary.json").read_text()); recs = [json.loads(l) for l in (d / "results.jsonl").read_text().splitlines() if l.strip()]
        assert len(recs) == N and len({r["task_id"] for r in recs}) == N, (fam, cfg)
        assert all(r["total_tests"] == 200 and r["evaluation_target"] == "original benchmark masked.py" and r["ablation_variant"] == cfg for r in recs)
        correct = sum(1 for r in recs if r["fully_correct"]); assert correct == summ["fully_correct"]
        keep = [log[(cfg, r["task_id"])]["measured_keep_scorer"] for r in recs]; secs = [log[(cfg, r["task_id"])]["compression_seconds"] for r in recs]
        fails = {}
        for r in recs:
            if not r["fully_correct"]: fails[r["failure_classification"] or "unknown"] = fails.get(r["failure_classification"] or "unknown", 0) + 1
        rows.append(dict(family=fam, config=cfg, kind=s["kind"], requested_rate=float(s["requested_rate"]), budget_pp=s["budget_pp"], tmeb_set=s["tmeb_set"],
                         tmeb_measured_reduction=s["tmeb_measured_reduction"], tmeb_beta=s.get("tmeb_beta", ""), correct=correct, error_pp=round(100.0 * (1 - correct / N), 4),
                         mean_keep_scorer=round(sum(keep) / N, 4), mask_reinserted=sum(1 for r in recs if log[(cfg, r["task_id"])]["mask_reinserted"]),
                         compression_seconds_total=round(sum(secs), 1), compression_seconds_mean=round(sum(secs) / N, 3), failure_modes=json.dumps(fails, sort_keys=True),
                         failed_tasks=" ".join(sorted(r["task_id"] for r in recs if not r["fully_correct"]))))
        for key, field in (("node_type", "node_type"), ("position", "mask_position_bin")):
            groups = {}
            for r in recs: groups.setdefault(r[field], []).append(r["fully_correct"])
            for g, v in sorted(groups.items()):
                bym.append(dict(family=fam, config=cfg, kind=s["kind"], requested_rate=float(s["requested_rate"]), budget_pp=s["budget_pp"], breakdown=key, group=g, tasks=len(v), correct=sum(v), error_pp=round(100.0 * (1 - sum(v) / len(v)), 4)))
        audit[f"{fam}/{cfg}"] = dict(correct=correct, error_pp=rows[-1]["error_pp"], failure_modes=fails, extractor=summ.get("extractor"), target=summ.get("evaluation_target"))
(NEW / "results").mkdir(exist_ok=True)
with (NEW / "results/lcz_error_per_configuration.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
with (NEW / "results/lcz_error_by_mask_type.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(bym[0].keys())); w.writeheader(); w.writerows(bym)
(NEW / "audits").mkdir(exist_ok=True)
(NEW / "audits/stage5_lcz.json").write_text(json.dumps(dict(stage="STAGE 5 -- LongCodeZip empirical error (common-95)", families=FAMS, baseline_reference="Table 10 basis, 95/95 per family",
    pass_criterion="200 of 200 inputs", responses_regenerated=False, model_calls=0, per_configuration=audit), indent=2) + "\n")
print("%-7s %-18s %-10s %7s %7s %10s %8s" % ("family", "config", "kind", "rate", "keep", "correct/95", "E (pp)"))
for r in rows: print("%-7s %-18s %-10s %7.4f %7.4f %10d %8.3f" % (r["family"], r["config"], r["kind"], r["requested_rate"], r["mean_keep_scorer"], r["correct"], r["error_pp"]))
