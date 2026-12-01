# Paper values: the whole-number tables

The paper prints whole problems in Table 4 for every model and uses the resulting error rates in Sections 7 to 10.
This folder holds those values, derived from the stored runs by `build_paper_values.py`. The script calls no
model and changes no file outside this folder; run it from the repository root to regenerate everything here.

| File | Paper | Contents |
|---|---|---|
| `table4_common95.csv`, `table4_common95_totals.csv` | Table 4 | Correct count of 95, error rate and token share per model and strategy, with the source of each count and the stored value it was derived from. |
| `table5_own_solved.csv` | Table 5 | The same for each model's own solved set, reformatted from `ablation/per_model/combined/per_model_category_summary.csv`. |
| `common95_selections_whole_number.csv` | Figures 2, 3, 6 and 8 | The 240 common-solved-set configurations selected with the Table 4 error rates: strategies, predicted error, measured error, token reductions, whether the constraint is met, and the stored selection for comparison. |
| `table8_common95_whole_number.csv` | Table 8, left half | Constraints met, mean and mean absolute difference between measured and predicted error, largest token deviation, per model and problem. |
| `selections_changed_by_rounding.csv` | | The configurations whose selection differs from the stored one. |

## Where each Table 4 count comes from

| Model | Count |
|---|---|
| Qwen | Run 1. The five stored runs are identical. |
| GLM | Runs 2 to 5, which are identical. Run 1 differs in six strategies. |
| Claude, GPT | The mean over the ten stored runs, rounded half up to a whole problem. Column `stored_correct` gives the mean. |

No single Claude or GPT run equals its Table 4 column; `ablation/common95/repetitions/aggregate/per_run_category_counts.csv`
has the counts of every run.

## How the selections were recomputed

The heuristic code is taken unchanged from `optimization/common95/scripts/run_heuristics_bench95.py`; only the
error rates differ from `optimization/common95/`. Each selected set gets the error measured when that set was
executed (`empirical_validation/common95/results_asrun/empirical_error_per_subset.csv`). A selection of one
strategy takes its Table 4 value. Every selected set had been executed, so no measured value is missing.

Rounding changes six selections (`selections_changed_by_rounding.csv`). Rounding also creates exact ties between
sets with the same predicted error, for example Imports and Blanks for GPT. Where several sets are optimal the
script reports the one the heuristic returns, which can differ from the stored selection in the columns
`stored_strategies` and `stored_measured_error`.

The budget grid, the MILP comparison, the β selection and the LongCodeZip comparison were not recomputed; their
files under `optimization/`, `beta_selection/` and `longcodezip/` use the unrounded means.
