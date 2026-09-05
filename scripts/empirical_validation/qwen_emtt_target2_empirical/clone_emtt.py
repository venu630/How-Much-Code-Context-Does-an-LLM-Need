#!/usr/bin/env python3
"""Instantiate a token-target copy of the EMTT experiment from the 2% template.
Only the experiment name and the TARGET_PCT constant change; the frozen
reference material is copied byte-for-byte and digest-verified."""
import hashlib, re, shutil, sys
from pathlib import Path

DA  = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
SRC = DA / "qwen_emtt_target2_empirical"
P   = int(sys.argv[1])
DST = DA / ("qwen_emtt_target%d_empirical" % P)

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

for d in ("scripts","scripts/reference","reference","configs","selection","datasets","prompts",
          "manifests","raw_outputs","evaluated_outputs","token_counts","analysis","tables",
          "audits","logs","reports"):
    (DST / d).mkdir(parents=True, exist_ok=True)

for rel in ("scripts/reference/run_heuristics.py",
            "reference/qwen_strategy_inputs_released.csv",
            "reference/qwen_emtt_heuristic_results_released.csv"):
    shutil.copy2(SRC / rel, DST / rel)
    assert sha(SRC / rel) == sha(DST / rel), rel

STAGES = ["stage12_emtt.py","stage3_build_combinations.py","stage4_make_config.py",
          "stage4_generate_qwen.py","stage4a_import_frozen.py","stage5_evaluate_qwen.py",
          "stage6_tokens.py","stage567_emtt.py"]
for name in STAGES:
    t = (SRC / "scripts" / name).read_text()
    n1 = t.count("qwen_emtt_target2_empirical")
    t = t.replace("qwen_emtt_target2_empirical", "qwen_emtt_target%d_empirical" % P)
    t, n2 = re.subn(r"^TARGET_PCT = 2\.0", "TARGET_PCT = %d.0" % P, t, flags=re.M)
    (DST / "scripts" / name).write_text(t)
    print("  %-32s name x%-2d target x%d" % (name, n1, n2))
print("root: %s" % DST)
