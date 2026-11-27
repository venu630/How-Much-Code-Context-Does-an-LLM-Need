#!/usr/bin/env python3
# LOCAL-MODEL REPETITION STUDY local_rep03: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/generate_qwen_bench95_ablation_v1.py by build_local_rep_roots.py (2026-11-17); mechanical substitutions only, see PORT_LOG.json. Same prompts, settings, server launch, extractor, evaluator and pass criterion as run 1.
# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/generate_qwen_final91_ablation_v1.py onto the 95-task bench95 ablation
# by port_exec_bench95.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.
# PORTED 2026-10-28 from rq1_final56_ablation_execution_v1/scripts/generate_qwen_final56_ablation_v1.py onto the
# 95-task final_dataset ablation by port_exec_scripts_bench95.py; mechanical
# path/count substitutions only, see PORT_LOG.json.
"""
Qwen3-Coder-Next Q8_0 ablation generation for rq1_bench95_ablation_execution_local_rep03.

LINEAGE
  new     : rq1_bench95_ablation_execution_local_rep03/scripts/generate_qwen_bench95_ablation_v1.py
  derived : common_solved_kit/scripts/generate_qwen.py
  changes : thin entry point only. The shared driver is generate_common_v1.py,
            which imports the frozen kit generator and invokes its verbatim
            request function. No decoding parameter, retry policy or resume
            rule differs from the baseline.

Expected units: 11 categories x 95 tasks = 1045.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import generate_common_v1 as driver

if __name__ == "__main__":
    driver.run("qwen")
