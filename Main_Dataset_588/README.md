# Main Dataset — 588 Problems

This folder contains all 588 Python problems. Each problem has 200 test inputs and expected outputs.

Open `problems/` to find the problems. Each problem folder includes:

- `original.py`: the complete code.
- `masked.py`: the code with a section replaced by `[MASK]`.
- `ground_truth.py`: the missing section of code.
- `statement.txt`: the problem description.
- `prompt.txt`: the prompt given to the model.
- `inputs.jsonl`: test inputs and expected outputs (compressed as `.gz` for one problem).
- `input_generator.py`: code used to create inputs.
- `metadata.json` and `inputs_summary.json`: problem and input details.
- `mutation/`: modified code versions used to check the tests.

`problem_ids.txt` lists the problems. `manifest.jsonl` contains their details.

The model's job is to fill in the missing code and pass all 200 tests.

Source: Project CodeNet (CDLA-Permissive-2.0).
