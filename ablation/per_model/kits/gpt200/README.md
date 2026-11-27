# solved_kit_bench_gpt200

The 200 problems of the 588-problem differential benchmark (benchmark_1212_v1) that GPT-5.4-mini solved (200/200 agreement with the original program), with its benchmark responses. Same layout and scripts as ../common_solved_kit_bench95 (the 95 common tasks are included). Composition: If 72, For 69, While 59; first 73, middle 46, last 81.
`python scripts/self_check.py` must report 200/200 for gpt (200/200 inputs). Program execution uses <SERVER_ROOT>/benchmark_1212_v1/venv_prog/bin/python with PYTHONHASHSEED=0.

Evaluator early stops (per-model study, verdict-preserving): 10 consecutive timed-out inputs end a candidate; the first candidate that passes all 200 inputs ends the candidate loop. See scripts/patch_kit_early_stop.py and configs/*.json evaluation.early_stop.
