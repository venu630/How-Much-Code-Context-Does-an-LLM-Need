# solved_kit_bench_glm161

The 161 problems of the 588-problem differential benchmark (benchmark_1212_v1) that GLM-4.5-Air Q5_K_M solved (200/200 agreement with the original program), with its benchmark responses. Same layout and scripts as ../common_solved_kit_bench95 (the 95 common tasks are included). Composition: If 54, For 55, While 52; first 67, middle 32, last 62.
`python scripts/self_check.py` must report 161/161 for glm (200/200 inputs). Program execution uses <SERVER_ROOT>/benchmark_1212_v1/venv_prog/bin/python with PYTHONHASHSEED=0.

Evaluator early stops (per-model study, verdict-preserving): 10 consecutive timed-out inputs end a candidate; the first candidate that passes all 200 inputs ends the candidate loop. See scripts/patch_kit_early_stop.py and configs/*.json evaluation.early_stop.
