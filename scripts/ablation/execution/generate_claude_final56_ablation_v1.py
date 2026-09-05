#!/usr/bin/env python3
"""
Claude Sonnet 4.6 ablation generation for rq1_final56_ablation_execution_v1.

LINEAGE
  new     : rq1_final56_ablation_execution_v1/scripts/generate_claude_final56_ablation_v1.py
  derived : common_solved_kit/scripts/generate_claude.py
  changes : thin entry point only. The shared driver is generate_common_v1.py,
            which imports the frozen kit generator and invokes its verbatim
            request function. No decoding parameter, retry policy or resume
            rule differs from the baseline.

Expected units: 11 categories x 56 tasks = 616.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import generate_common_v1 as driver

if __name__ == "__main__":
    driver.run("claude")
