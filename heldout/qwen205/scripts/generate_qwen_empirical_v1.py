#!/usr/bin/env python3
# PORTED 2026-11-29 for heldout_qwen205_v1 (held-out validation, qwen: H=110 problems of the own solved set outside the common 95) from <SERVER_ROOT>/empirical_bench_qwen205_v1/scripts/generate_qwen_empirical_v1.py; substitutions in PORT_LOG.json.
# PORTED 2026-11-21 for heldout_qwen205_v1 (per-model empirical validation, qwen N=205) from <SERVER_ROOT>/ablation_dataset_bench_qwen205/rq1_bench_qwen205_ablation_execution_v1/scripts/generate_qwen_bench_qwen205_ablation_v1.py; substitutions in PORT_LOG.json.
# PER-MODEL STUDY bench_qwen205: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/generate_qwen_bench95_ablation_v1.py by build_model_study_bench.py (execution)
# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/generate_qwen_final91_ablation_v1.py onto the 205-task bench_qwen205 ablation
# by port_exec_bench_qwen205.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.
# PORTED 2026-10-28 from rq1_final56_ablation_execution_v1/scripts/generate_qwen_final56_ablation_v1.py onto the
# 205-task final_dataset ablation by port_exec_scripts_bench_qwen205.py; mechanical
# path/count substitutions only, see PORT_LOG.json.
"""
Qwen3-Coder-Next Q8_0 ablation generation for rq1_bench_qwen205_ablation_execution_v1.

LINEAGE
  new     : rq1_bench_qwen205_ablation_execution_v1/scripts/generate_qwen_bench_qwen205_ablation_v1.py
  derived : common_solved_kit/scripts/generate_qwen.py
  changes : thin entry point only. The shared driver is generate_common_v1.py,
            which imports the frozen kit generator and invokes its verbatim
            request function. No decoding parameter, retry policy or resume
            rule differs from the baseline.

Expected units: 11 categories x 205 tasks = 2255.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import generate_common_emp_v1 as driver

if __name__ == "__main__":
    driver.run("qwen")
