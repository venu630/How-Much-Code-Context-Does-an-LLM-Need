#!/usr/bin/env python3
# PORTED 2026-11-21 for empirical_bench_claude309_v1 (per-model empirical validation, claude N=309) from <SERVER_ROOT>/empirical_bench95_v1/scripts/stage2_select_sets.py; substitutions in PORT_LOG.json.
"""STAGE 2 -- the configurations and distinct category sets to validate, read from the Section 3
heuristic results of all four models (final grid). Writes selection/configurations.csv (one row per
model x problem x beta x level), selection/unique_combinations.csv (distinct sets over all models,
built once each) and selection/model_subsets.json (which sets each model generates)."""
import csv, json
from pathlib import Path
NEW = Path("<SERVER_ROOT>/empirical_bench_claude309_v1")
H = NEW / "heuristics"; FAMS = ["claude"]
NAME = {}
for fam in FAMS:
    for r in csv.DictReader((H / f"{fam}_strategy_inputs.csv").open()): NAME[r["Category"]] = r["Name"]
def sid(cats): return "(empty)" if cats == "(empty)" else "sub-" + "-".join(cats.split("+"))
conf = []
for fam in FAMS:
    for r in csv.DictReader((H / f"{fam}_tmeb_heuristic_results.csv").open()):
        conf.append(dict(model_family=fam, problem="TMEB", beta=r["beta"], level=r["Error budget (pp)"], level_unit="pp", subset_id=sid(r["Selected categories"]),
                         categories=r["Selected categories"], names=r["Selected names"], size=r["|S|"], predicted_error_pp=r["Predicted combined error (pp)"],
                         predicted_tokens_removed=r["Total token reduction"], predicted_token_pct=r["Token reduction %"], constraint_satisfied_predicted=r["Error budget satisfied"]))
    for r in csv.DictReader((H / f"{fam}_emtt_heuristic_results.csv").open()):
        conf.append(dict(model_family=fam, problem="EMTT2", beta=r["beta"], level=r["Token target %"], level_unit="%", subset_id=sid(r["Selected categories"]),
                         categories=r["Selected categories"], names=r["Selected names"], size=r["|S|"], predicted_error_pp=r["Predicted combined error (pp)"],
                         predicted_tokens_removed=r["Actual modeled token reduction"], predicted_token_pct=r["Achieved token reduction %"], constraint_satisfied_predicted=r["Token target satisfied"]))
assert len(conf) == 50, len(conf)
with (NEW / "selection/configurations.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(conf[0].keys())); w.writeheader(); w.writerows(conf)
uniq = {}
for c in conf:
    if c["subset_id"] == "(empty)": continue
    u = uniq.setdefault(c["subset_id"], dict(subset_id=c["subset_id"], categories=c["categories"], category_names="+".join(NAME[x] for x in c["categories"].split("+")),
                                            size=len(c["categories"].split("+")), models=set(), n_configs=0, **{f"{fam}_configs": 0 for fam in FAMS}))
    u["models"].add(c["model_family"]); u["n_configs"] += 1; u[f"{c['model_family']}_configs"] += 1
rows = sorted(uniq.values(), key=lambda u: (u["size"], u["categories"]))
for u in rows: u["models"] = ";".join(f for f in FAMS if f in u["models"])
with (NEW / "selection/unique_combinations.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
ms = {fam: sorted({c["subset_id"] for c in conf if c["model_family"] == fam and c["subset_id"] != "(empty)"}) for fam in FAMS}
(NEW / "selection/model_subsets.json").write_text(json.dumps(ms, indent=1) + "\n")
empties = {fam: sum(1 for c in conf if c["model_family"] == fam and c["subset_id"] == "(empty)") for fam in FAMS}
print("configurations:", len(conf), "| distinct non-empty sets over all models:", len(rows), "| per model:", {f: len(ms[f]) for f in FAMS}, "| empty selections:", empties)
print("prompts to generate:", {f: 309 * len(ms[f]) for f in FAMS}, "total", 309 * sum(len(v) for v in ms.values()))
