#!/usr/bin/env python3
"""
STAGE 5 -- offline evaluation of the FROZEN Stage 4 Qwen responses.

LINEAGE
  evaluator : heuristic_empirical_validation_v1/scripts/evaluate_hev_v1.py
  scorer    : common_solved_kit/scripts/evaluate_kit.py  (process_one)
  extractor : unified_extractor_v1 (58a_extract_unified_final454.py)
  status    : all IMPORTED from their original locations, never copied and
              never edited. Only the kit's experiment-root globals are rebound
              so config, manifests and outputs resolve to this experiment.

  unchanged : extractor, [MASK] splice semantics, ast.parse syntax check,
              8 second run timeout, normalised stdout comparison, 5-of-5 pass
              criterion, failure taxonomy.

No model is called. No response is regenerated. The completion is spliced into
the ORIGINAL 56-task benchmark masked.py and the ORIGINAL five tests are run;
visible_code_ablated.py is never executed.
"""
import sys
from pathlib import Path

DA  = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
HEV = DA / "heuristic_empirical_validation_v1"
NEW = DA / "qwen_tmeb_budgetsweep_empirical"
EXPERIMENT = "qwen_tmeb_budgetsweep_empirical"

sys.path.insert(0, str(HEV / "scripts"))
sys.dont_write_bytecode = True

import hev_kit_v1 as ak
ak.EXPERIMENT      = EXPERIMENT
ak.EXPERIMENT_ROOT = NEW
ak.ABLATION_ROOT   = NEW
ak.CONFIG_DIR      = NEW / "configs"
ak.MANIFEST_DIR    = NEW / "manifests"
ak.VARIANTS_DIR    = NEW / "datasets"

import evaluate_hev_v1 as ev

if __name__ == "__main__":
    sys.argv = [sys.argv[0], "--model", "qwen", "--categories", "all"] + sys.argv[1:]
    ev.main()
