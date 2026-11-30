#!/usr/bin/env python3
# PORTED 2026-11-27 for longcodezip_bench95_beta71_v1 (LongCodeZip vs TMEB at 71 pp across beta); experiment-name substitution only.
"""claude generation for longcodezip_bench95_beta71_v1: thin entry point; the shared driver generate_common_emp_v1 imports the frozen
kit generator (or the direct cache-off llama-server client for qwen/glm) and sends the run-1 request. 10 configs x 95 = 950 units."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate_common_emp_v1 as driver
if __name__ == "__main__":
    driver.run("claude")
