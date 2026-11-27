#!/usr/bin/env python
"""Repetition study: regenerate the 95 unablated baseline prompts (kit manifest_with_prompts.jsonl) with the kit's own
frozen generator and run-1 settings, writing into <rep_root>/baseline_generation/<family>/ (never the kit's own dirs).
Usage: generate_baseline_rep.py <claude|gpt> [extra generator args]"""
import importlib.util, sys
from pathlib import Path
KIT_SCRIPTS = Path("<SERVER_ROOT>/common_solved_kit_bench95_reps/scripts"); sys.path.insert(0, str(KIT_SCRIPTS))
fam = sys.argv[1]
spec = importlib.util.spec_from_file_location(f"kit_generate_{fam}", KIT_SCRIPTS / f"generate_{fam}.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
out = Path(__file__).resolve().parent.parent / "baseline_generation" / fam
m.RAW_DIR = out; m.RAW_INDEX = out / m.RAW_INDEX.name; m.REPORT = out / m.REPORT.name
sys.argv = [sys.argv[0], "--all"] + sys.argv[2:]
m.main()
