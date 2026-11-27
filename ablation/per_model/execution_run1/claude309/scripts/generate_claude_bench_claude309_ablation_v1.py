#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/generate_claude_bench95_ablation_v1.py by build_model_study_bench.py (execution)
# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/generate_claude_final91_ablation_v1.py onto the 309-task bench_claude309 ablation
# by port_exec_bench_claude309.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.
# PORTED 2026-10-28 from rq1_final56_ablation_execution_v1/scripts/generate_claude_final56_ablation_v1.py onto the
# 309-task final_dataset ablation by port_exec_scripts_bench_claude309.py; mechanical
# path/count substitutions only, see PORT_LOG.json.
"""
Claude Sonnet 4.6 ablation generation for rq1_bench_claude309_ablation_execution_v1.

LINEAGE
  new     : rq1_bench_claude309_ablation_execution_v1/scripts/generate_claude_bench_claude309_ablation_v1.py
  derived : common_solved_kit/scripts/generate_claude.py
  changes : thin entry point only. The shared driver is generate_common_v1.py,
            which imports the frozen kit generator and invokes its verbatim
            request function. No decoding parameter, retry policy or resume
            rule differs from the baseline.

Expected units: 11 categories x 309 tasks = 3399.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import generate_common_v1 as driver

if __name__ == "__main__":
    driver.run("claude")
