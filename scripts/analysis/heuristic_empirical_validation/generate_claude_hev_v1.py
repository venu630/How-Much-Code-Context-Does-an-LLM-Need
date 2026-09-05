#!/usr/bin/env python3
"""
Claude Sonnet 4.6 combination generation for heuristic_empirical_validation_v1.

LINEAGE
  new     : heuristic_empirical_validation_v1/scripts/generate_claude_hev_v1.py
  derived : rq1_final56_ablation_execution_v1/scripts/generate_claude_final56_ablation_v1.py
  changes : thin entry point only. The shared driver is generate_hev_v1.py,
            which differs from the frozen generate_common_v1.py by exactly one
            line (the kit import). No decoding parameter, retry policy, timeout,
            concurrency or resume rule differs from the baseline ablation run.

This model runs ONLY the category subsets its own TMEB/EMTT tables selected.
Expected units: 9 subsets x 56 tasks = 504.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import generate_hev_v1 as driver

if __name__ == "__main__":
    driver.run("claude")
