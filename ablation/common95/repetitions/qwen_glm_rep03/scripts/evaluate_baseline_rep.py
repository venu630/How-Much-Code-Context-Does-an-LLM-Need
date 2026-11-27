#!/usr/bin/env python
"""Local-model repetition study: evaluate <rep_root>/baseline_generation/<family>/ with the kit's frozen evaluator (unified
extractor, 200 inputs, 8 s). Outputs: <kit_reps>/experiments/<family>/offline_outputs_rep03 and offline_reports_rep03.
Usage: evaluate_baseline_rep.py <qwen|glm> [extra evaluator args]"""
import sys
from pathlib import Path
KIT_SCRIPTS = Path("<SERVER_ROOT>/common_solved_kit_bench95_reps/scripts"); sys.path.insert(0, str(KIT_SCRIPTS))
import evaluate_kit as driver
fam = sys.argv[1]; root = Path(__file__).resolve().parent.parent
sys.argv = [sys.argv[0], "--all", "--raw-dir", str(root / "baseline_generation" / fam), "--out-suffix", "_rep03"] + sys.argv[2:]
driver.run(fam)
