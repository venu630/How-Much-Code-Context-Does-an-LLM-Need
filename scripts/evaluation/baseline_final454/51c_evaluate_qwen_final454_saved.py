#!/usr/bin/env python3
"""
Qwen3-Coder-Next Q8_0 offline saved-completion evaluation for the final-454 baseline.

Derived from old_dataset_198/scripts/31c_evaluate_qwen_final198_saved.py.

Thin entry point. The shared driver lives in evaluate_final454_common.py and
the model-specific extraction logic in 51a_extract_qwen_final454.py,
which was copied verbatim from the frozen final-198 screening script.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import evaluate_final454_common as driver

if __name__ == "__main__":
    driver.run("qwen")
