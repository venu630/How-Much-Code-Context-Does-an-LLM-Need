#!/usr/bin/env python3
"""
Instantiate a budget-E copy of the TMEB empirical experiment.

The budget-10 experiment is the template. Every script is copied with two
mechanical substitutions -- the experiment name/file stem, and the error
budget constant -- and nothing else. The frozen reference material (the
validated heuristic implementation and the released cross-check tables) is
copied byte-for-byte and digest-verified.

usage: clone_budget.py <BUDGET>
"""
import hashlib, re, shutil, sys
from pathlib import Path

DA  = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
SRC = DA / "qwen_tmeb_budget10_empirical"
E   = int(sys.argv[1])
DST = DA / ("qwen_tmeb_budget%d_empirical" % E)

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

for d in ("scripts", "scripts/reference", "reference", "configs", "selection",
          "datasets", "prompts", "manifests", "raw_outputs", "evaluated_outputs",
          "token_counts", "analysis", "tables", "audits", "logs", "reports"):
    (DST / d).mkdir(parents=True, exist_ok=True)

# frozen reference material -- copied verbatim, digest-checked
for rel in ("scripts/reference/run_heuristics.py",
            "reference/qwen_strategy_inputs_released.csv",
            "reference/qwen_tmeb_heuristic_results_released.csv"):
    shutil.copy2(SRC / rel, DST / rel)
    assert sha(SRC / rel) == sha(DST / rel), rel
    print("verbatim  %-52s %s" % (rel, sha(DST / rel)[:12]))

# stage scripts -- name and budget substituted, nothing else
STAGES = ["stage12_recover_and_tmeb.py", "stage3_build_combinations.py",
          "stage4_make_config.py", "stage4_generate_qwen.py",
          "stage5_evaluate_qwen.py", "stage5_empirical_error.py",
          "stage6_tokens.py", "stage6_final_table.py", "stage7_plot.py"]
for name in STAGES:
    t = (SRC / "scripts" / name).read_text()
    n_name = t.count("budget10")
    t = t.replace("budget10", "budget%d" % E)
    n_bud = 0
    t, n = re.subn(r"^(BUDGET\s*=\s*)10\.0$", r"\g<1>%.1f" % E, t, flags=re.M)
    n_bud += n
    t, n = re.subn(r"^(BUDGET\s*)= 10\.0$", r"\g<1>= %.1f" % E, t, flags=re.M)
    n_bud += n
    (DST / "scripts" / name).write_text(t)
    print("templated %-52s name x%-2d budget x%d" % (name, n_name, n_bud))

print("\nexperiment root: %s" % DST)
