# Paper values

The tables and figure data of the paper as printed, and the numbers quoted in its text, computed from the files of
this repository. Two scripts produce everything here. They call no model, use only the Python standard library and
change nothing outside this folder. Run them from the repository root:

```
python paper_values/build_paper_values.py
python paper_values/check_paper_numbers.py
```

| File | Paper | Contents |
|---|---|---|
| `table2_baseline_accuracy.csv` | Table 2 | Correct completions and accuracy on the 588 problems, by mask type and position. |
| `table4_single_strategy.csv` | Table 4 | Err% and Tok% of every strategy on the common-solved set (Com) and on each model's own solved set (Own), with the correct counts and the source of each count. |
| `table4_baseline_tokens.csv` | Section 5.3 | Baseline token counts and aggregate errors of both sets. |
| `table5_heuristic_vs_milp.csv` | Table 5 | Strict and tie-adjusted agreement of the heuristics with the exact MILP, and the number of configurations with several optimal sets. |
| `selections_common_solved.csv`, `selections_own_solved.csv` | Sections 6.6, 8.1, 8.2 | One row per configuration (240 and 200): selected strategies, predicted and measured error, predicted and measured token reduction, whether the constraint is met, where the measured value comes from. |
| `table6_empirical_validation.csv` | Table 6 | Constraints met, mean and mean absolute difference between measured and predicted error, largest token deviation, per model and problem, for both sets. |
| `figure3_selection_results.csv` | Figure 3 | Token reduction against the error budget (TMEB) and predicted error against the token target (EMTT), for every β. |
| `figure4_measured_minus_predicted.csv` | Figure 4 | Measured minus predicted error of every configuration. |
| `section83_beta_selection.csv` | Section 8.3 | The β and the strategy set chosen by Algorithms 3 and 4 for every model and budget or target, with the measured outcome. |
| `section84_longcodezip_pairs.csv` | Section 8.4 | The 24 pairs of a budget-aware TMEB selection and the LongCodeZip run matched to its token reduction. |
| `paper_numbers.csv` | Sections 4 to 10 | The numbers quoted in the paper: where each is quoted, the printed value, the value recomputed here and the files it comes from. |

## Table 4

| Column | Count of correct completions |
|---|---|
| Com, Qwen | Run 1. The five stored runs are identical. |
| Com, GLM | Runs 2 to 5, which are identical. Run 1 differs in six strategies. |
| Com, Claude and GPT | The mean over the ten stored runs, rounded half up to a whole problem. Column `stored_correct_com` gives the mean. |
| Own, all models | The stored run of each model's own solved set. |

`ablation/common95/repetitions/aggregate/per_run_category_counts.csv` has the counts of every run.

## Selections

**Common-solved set.** The heuristic code is taken unchanged from
`optimization/common95/scripts/run_heuristics_bench95.py` and applied to the Table 4 error rates. For Claude and GPT
these rates are whole problems, so a few sets have exactly the same predicted error or token reduction. Where the
selection stored under `optimization/common95/` (the one that was executed first) is as good as the one the heuristic
returns on the Table 4 rates, the stored selection is kept; this happens in three configurations. Three other
selections differ from the stored ones. Column `note` marks all six.

**Own solved sets.** The stored selections of `optimization/per_model/`.

**β = 0 under EMTT.** At β = 0 the predicted error of a set is the error of its most damaging member, so the members
below it do not change the prediction. Where that member alone reaches the token target, the configuration is
reported as that one strategy (five configurations on the common-solved set, six on the own solved sets; column
`note`). The larger sets were executed too, and their records are under `empirical_validation/`.

**Measured values.** A selection of one strategy is the same prompt as the ablation variant and carries its Table 4
value. A selection of several strategies carries the error and the token reduction measured when that set was
executed (`empirical_validation/*/results_asrun/`). Every selection had been executed.

## Which error rates each section uses

Table 4, Table 6, Figures 3 and 4 and Sections 6.6, 8.1 and 8.2 use the Table 4 rates. The budget grid of
Section 6.5, the MILP comparison of Section 7 (Table 5), the β selection of Section 8.3 and the LongCodeZip comparison
of Section 8.4 were computed from the unrounded ten-run means of Claude and GPT, as stored under
`optimization/common95/`, `beta_selection/` and `longcodezip/`; the files here for those sections are read from
there. Qwen, GLM and the own solved sets have one set of rates.
