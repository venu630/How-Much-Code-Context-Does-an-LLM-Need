#!/usr/bin/env python3
"""
STAGE 4 -- Qwen3-Coder-Next Q8_0 generation for the two unique TMEB(E=10 pp)
combinations. 2 subsets x 56 tasks = 112 generations.

LINEAGE
  driver : heuristic_empirical_validation_v1/scripts/generate_hev_v1.py
  kit    : heuristic_empirical_validation_v1/scripts/hev_kit_v1.py
  status : both are IMPORTED from their original location, never copied and
           never edited. The only change is that the kit's experiment-root
           globals are rebound to this experiment root before the driver is
           imported, so that config, manifests and outputs resolve here.

  unchanged: temperature, seed, top_k, top_p, num_ctx, num_predict, stream,
             keep_alive, api timeout, retry policy (none), concurrency 1,
             sleep 0.0, resume rule, prompt format, extractor, evaluator.

This script never imports the evaluator, never reads tests.json and never
executes a benchmark program. Generation and evaluation stay separate.
"""
import sys
from pathlib import Path

DA  = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
HEV = DA / "heuristic_empirical_validation_v1"
NEW = DA / "qwen_tmeb_budgetsweep_empirical"
EXPERIMENT = "qwen_tmeb_budgetsweep_empirical"

sys.path.insert(0, str(HEV / "scripts"))
sys.dont_write_bytecode = True

import hev_kit_v1 as ak                       # frozen kit, imported not copied

# rebind the experiment-root globals only; every function reads them at call time
ak.EXPERIMENT      = EXPERIMENT
ak.EXPERIMENT_ROOT = NEW
ak.ABLATION_ROOT   = NEW                      # guard root for the eval-target check
ak.CONFIG_DIR      = NEW / "configs"
ak.MANIFEST_DIR    = NEW / "manifests"
ak.VARIANTS_DIR    = NEW / "datasets"

import generate_hev_v1 as driver              # picks up the same patched ak

if __name__ == "__main__":
    driver.run("qwen")
