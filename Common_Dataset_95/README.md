# Common Dataset — 95 Problems

These are the 95 problems that all four models solved: Claude, GPT, Qwen, and GLM. Each model passed all 200 tests for each problem.

- `dataset/tasks/`: the 95 problems, with code, descriptions, prompts, and tests.
- `baseline_generations/`: the models' saved answers.
- `prompts/`: the prompts given to the models.
- `dataset/manifest.jsonl`: the problem list and details.
- `dataset/provenance.json`: how the problems were selected.
- `scripts/`, `configs/`, and `results/`: supporting code, settings, and saved results.

These problems come from [Main_Dataset_588](../Main_Dataset_588/) and are included in every model's folder in [Model_Own_Solved_Set](../Model_Own_Solved_Set/).
