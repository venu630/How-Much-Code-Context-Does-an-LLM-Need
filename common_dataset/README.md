# Common-Solved Kit, benchmark_1212_v1 / 588-problem differential benchmark (95 tasks)

Same layout and semantics as ../common_solved_kit_final91, rebuilt on the 588-problem differential-testing benchmark
(benchmark_1212_v1): official CodeNet statement prompts (no tests shown) and 200 generated mask-covering inputs per
task whose expected output is the original program's output. Contains the 95 tasks that **all four models solved
(200/200 agreement)**.

Composition: If 32, For 34, While 29 ·
first third 40, middle 14, last 41.

`python scripts/self_check.py` must report 95/95 for every model on baseline_generations/ (200/200 inputs).
Program execution uses <SERVER_ROOT>/benchmark_1212_v1/venv_prog/bin/python with PYTHONHASHSEED=0 (kit scripts/52a run_solution).
Model-facing: prompt.txt only. Withheld: ground_truth.py, original.py, tests.json, metadata.json.
