# Reproduction guide

All paths below are **relative to the repository root**.

Two kinds of step appear:

* **`NO MODEL EXECUTION REQUIRED`** — reproducible from the files in this
  repository alone. This covers every reported table and figure that is not a
  fresh generation: the benchmark statistics, the ablation construction, the
  token measurements, re-evaluation of stored completions, all optimisation
  results, and all plots.
* **`MODEL/API EXECUTION REQUIRED`** — needs the model weights or a provider
  API key. These steps regenerate completions and will not reproduce the
  paper's numbers bit-for-bit unless the same model version answers identically.

## 0. Environment

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install numpy scipy transformers tiktoken
```

`scipy >= 1.9` is required for `scipy.optimize.milp` (HiGHS). `transformers`
and `tiktoken` are required only for token counting. The hardware and software
the study actually ran on are recorded in
`reproduction/environment/` and `benchmark/construction/reports/environment_report.txt`.

A note on paths: the historical records in this package (evaluation records,
audit JSON, logs) contain the absolute paths of the machine the study ran on.
They are preserved unmodified because they are part of the provenance chain.
Scripts you re-run will need their root path pointed at your checkout — see
`exclusions/EXCLUDED_ARTIFACTS.md`, "Portability limitations".

---

## A. Verify the released benchmark — `NO MODEL EXECUTION REQUIRED`

```bash
# integrity of the whole package
shasum -a 256 -c CHECKSUMS.sha256          # macOS   (sha256sum -c on Linux)

# 454 task directories, each with six files
ls -d benchmark/final_454/tasks/task_* | wc -l          # -> 454
find benchmark/final_454/tasks -name 'tests.json' | wc -l   # -> 454

# five tests per task
python3 - <<'PY'
import json, glob
bad = [p for p in glob.glob('benchmark/final_454/tasks/*/tests.json')
       if len(json.load(open(p))['tests' ] if isinstance(json.load(open(p)), dict) else json.load(open(p))) != 5]
print('tasks whose test count is not 5:', len(bad))
PY

# 56-task common-solved subset
ls -d benchmark/common_solved_56/tasks/task_* | wc -l   # -> 56
```

The independent verification the paper reports is
`benchmark/audits/stage16_final_audit.json`; the reconstruction property
`original == masked with the mask region replaced by ground_truth` is checked
there per task.

## B. Reconstruct the benchmark statistics — `NO MODEL EXECUTION REQUIRED`

The construction funnel, the category distributions, the test-validation
counts and the verified-properties table are all derived from

* `benchmark/construction/reports/` (per-stage JSON and text reports),
* `benchmark/manifests/` (the filtering and construction manifests),
* `benchmark/audits/`.

The pipeline stages that produced them are `scripts/benchmark/pipeline/00_*.py`
through `16_final_audit.py`. Re-running stages 00–02 requires the full Project
CodeNet corpus, which is not redistributed here (see
`exclusions/EXCLUDED_ARTIFACTS.md`); stages from mask selection onward can be
re-run against the released manifests.

## C. Recreate the atomic ablations — `NO MODEL EXECUTION REQUIRED`

```bash
python3 scripts/ablation/construction/build_baseline_ownership_v2.py
python3 scripts/ablation/construction/final56_ownership_v2.py
python3 scripts/ablation/construction/build_final56_ablation_datasets_v2.py
python3 scripts/ablation/construction/build_final56_manifests_v2.py
```

and then the audits that the paper reports:

```bash
python3 scripts/ablation/construction/audit_mutual_exclusivity_v2.py
python3 scripts/ablation/construction/audit_cross_category_v2.py
python3 scripts/ablation/construction/audit_source_integrity_v2.py
python3 scripts/ablation/construction/audit_final_all_11_integrity_v2.py
python3 scripts/ablation/construction/test_ownership_regression_v2.py
```

Compare against the released `category_ablation/atomic_datasets/`,
`category_ablation/manifests/` and `category_ablation/audits/`. The construction
is deterministic: the rebuilt datasets should be byte-identical.

## D. Reproduce the token measurements — `NO MODEL EXECUTION REQUIRED`

```bash
python3 scripts/token_measurement/validate_final56_baseline_tokens_v1.py
python3 scripts/token_measurement/count_final56_ablation_tokens_v1.py
python3 scripts/token_measurement/join_final56_ablation_tokens_v1.py
python3 scripts/token_measurement/summarise_final56_ablation_tokens_v1.py
python3 scripts/token_measurement/audit_final56_ablation_tokens_v1.py
```

Tokenizer identities and pinned revisions are in
`token_measurement/configs/*.json`. Downloading a tokenizer requires network
access but no model inference. Expected outputs:

* baseline reproduction → `token_measurement/baseline/`
* per-category counts → `token_measurement/atomic/results/ablation_token_counts_long.csv`
* aggregates → `token_measurement/atomic/results/category_token_summary.csv`

The corrected token basis used by the optimisation sections is
`token_measurement/baseline/corrected/qwen_atomic_metrics_token_corrected_v2.csv`;
its audit is alongside it.

## E. Re-evaluate stored model completions — `NO MODEL EXECUTION REQUIRED`

Stored completions can be re-scored without contacting any model.

```bash
# baseline, unified extractor
python3 scripts/evaluation/baseline_final454/58a_extract_unified_final454.py
python3 scripts/evaluation/baseline_final454/58_evaluate_unified_final454.py
```

This is possible for **Qwen** from this package alone: its raw completions are
in `model_outputs/raw_outputs/qwen/`. For Claude, GPT and GLM the raw
completions are not redistributed, so re-evaluation from raw text requires you
to regenerate them (step E'). The released per-task evaluation records for all
four models are in `experiments/baseline/<model>/evaluation_unified/`.

### E'. Regenerate completions — `MODEL/API EXECUTION REQUIRED`

```bash
export ANTHROPIC_API_KEY=...   # or OPENAI_API_KEY
bash scripts/generation/baseline_final454/run_claude_final454_full.sh
```

Decoding parameters, client library versions and the exact model identifiers
are pinned in `configs/<model>/*_final454_baseline.json`.

## F. Reproduce the atomic-ablation tables — `NO MODEL EXECUTION REQUIRED`

```bash
python3 scripts/ablation/execution/analyse_final56_ablation_v1.py
python3 scripts/ablation/execution/join_token_reduction_v1.py
python3 scripts/ablation/execution/write_ablation_execution_report_v1.py
python3 scripts/ablation/execution/write_error_vs_tokens_table_v1.py
```

Inputs are the released evaluation records
(`experiments/atomic_ablation/evaluation/<model>/<category>/results.jsonl`) and
the token counts from step D. Outputs correspond to
`experiments/atomic_ablation/results/*.csv` and to the LaTeX tables in
`results/tables/latex/ablation_execution.tex` and
`ablation_error_vs_tokens_table.tex`.

Integrity checks the paper reports:

```bash
python3 scripts/ablation/execution/audit_generation_integrity_v1.py
python3 scripts/ablation/execution/audit_evaluation_integrity_v1.py
python3 scripts/ablation/execution/reproduce_baseline_eval_v1.py
```

## G. Run TMEB and EMTT — `NO MODEL EXECUTION REQUIRED`

```bash
python3 optimization/heuristics/run_heuristics.py            # Qwen
python3 optimization/heuristics/run_heuristics_claude.py
python3 optimization/heuristics/run_heuristics_gpt.py
python3 optimization/heuristics/run_heuristics_glm.py
```

Each script reads its model's eleven `(e_i, t_i)` measurements from
`optimization/results/<model>/<model>_strategy_inputs.csv` and sweeps
`beta in {0, 0.4, 0.61, 0.8, 1.0}` against five constraint levels, writing the
`*_tmeb_heuristic_results.csv`, `*_emtt_heuristic_results.csv` and the
selection / token / error matrices in `optimization/results/<model>/`.

`beta = 0.61` is not fitted here. It is the value calibrated from the eleven
singletons and the executed two-category pairs; its provenance is
`experiments/calibration/surrogate/` and `experiments/combinations/`.

## H. Run the MILP and the exhaustive validation — `NO MODEL EXECUTION REQUIRED`

```bash
# exact enumeration + MILP + heuristics on the surrogate instances,
# and the exact-vs-heuristic ground truth
python3 optimization/milp/stage16_17_optimize_v1.py

# optimiser self-tests (formulation invariants, boundary rules)
python3 optimization/exhaustive_validation/test_optimizers_v1.py

# MILP vs heuristic wall-clock, on the four real instances and a k=11..120 sweep
python3 optimization/milp/benchmark_runtime.py
```

`optimization/milp/optimizers_v1.py` provides `brute_force_tmeb`,
`brute_force_emtt`, `milp_tmeb`, `milp_emtt` (scipy/HiGHS) and the two
floor-sweep heuristics; `optimizers_nominal_v1.py` provides the cardinality
decomposition used when `beta` depends on `|S|`. Expected outputs:
`optimization/exhaustive_validation/qwen_{tmeb,emtt}_exact_vs_heuristic.csv`
and `optimization/results/runtime/*.csv`.

The MILP columns of the four per-model comparison grids reported in the paper
are the solver output transcribed into
`results/tables/latex/*_compare_with_milp.tex`; no separate CSV of those grids
was produced by the study. Re-running the two commands above regenerates them
from the same formulations. See `exclusions/EXCLUDED_ARTIFACTS.md`.

## I. Reproduce the combination analyses — `NO MODEL EXECUTION REQUIRED`

```bash
python3 scripts/analysis/combination_calibration/stage1_build_atomic_table_v1.py
python3 scripts/analysis/combination_calibration/stage2_enumerate_subset_space_v2.py
python3 scripts/analysis/combination_calibration/stage6_analyse_combination_results_v1.py
python3 scripts/analysis/combination_calibration/stage7_8_refit_v2.py
python3 scripts/analysis/combination_calibration/stage11_validate_frozen_surrogate_v1.py
python3 scripts/analysis/combination_calibration/stage13_enumerate_pareto_v1.py
python3 scripts/analysis/combination_calibration/stage14_15_derive_budgets_targets_v2.py
```

Inputs are the released per-combination evaluation records under
`experiments/combinations/*/evaluation/`. Outputs correspond to
`experiments/calibration/surrogate/`, `subset_space/` and `pareto/`.

The pair experiments behind `beta` are
`experiments/combinations/qwen_random_pair20/` and
`experiments/combinations/qwen_pair35_regression/`, with scripts under
`scripts/analysis/qwen_random_pair20/` and `scripts/analysis/qwen_pair35_regression/`.

## J. Reproduce the empirical-validation tables — `NO MODEL EXECUTION REQUIRED`

```bash
python3 scripts/analysis/heuristic_empirical_validation/stage9.py
python3 scripts/analysis/heuristic_empirical_validation/audit_hev.py
```

Inputs: `experiments/empirical_validation/heuristic_empirical_validation/`
(`selection/`, `evaluation/<model>/<subset>/results.jsonl`, `token_counts/`).
Outputs correspond to `analysis/tmeb_empirical_validation.csv`,
`analysis/emtt_empirical_validation.csv`,
`analysis/model_specific_prediction_vs_actual.csv` in the same directory, and
to `results/tables/latex/heuristic_empirical_validation.tex`.

For the Qwen budget and target sweeps:

```bash
python3 scripts/empirical_validation/qwen_tmeb_budget10_empirical/stage5_empirical_error.py
python3 scripts/empirical_validation/qwen_tmeb_budget10_empirical/stage6_tokens.py
python3 scripts/empirical_validation/qwen_tmeb_budget10_empirical/stage6_final_table.py
```

and the equivalent `stage567_sweep.py` / `stage567_emtt.py` for the sweep and
EMTT runs.

### J'. Re-execute a heuristic-selected subset — `MODEL/API EXECUTION REQUIRED`

```bash
python3 scripts/empirical_validation/qwen_tmeb_budget10_empirical/stage3_build_combinations.py
python3 scripts/empirical_validation/qwen_tmeb_budget10_empirical/stage4_generate_qwen.py
python3 scripts/empirical_validation/qwen_tmeb_budget10_empirical/stage5_evaluate_qwen.py
```

## K. Recreate the figures — `NO MODEL EXECUTION REQUIRED`

```bash
python3 scripts/plotting/qwen_tmeb_budget10_empirical/stage7_plot.py
```

and the equivalent plotting stage in each sweep directory. The fifteen released
figures are in `results/figures/` as both PDF (as used by the paper) and PNG.
`results/machine_readable/INDEX.csv` names, for every figure, the CSV it is
drawn from and the script that draws it.

The one figure that is not produced by a plotting script is the construction
pipeline diagram, which is TikZ source inside
`results/tables/latex/benchmark_construction.tex`; its counts come from
`benchmark/construction/reports/`.

## L. Rebuild the reported tables

The final tables are released as the LaTeX sources the paper compiles, in
`results/tables/latex/`. `00_main_document_section_order.tex` records the order
in which the paper includes them. Each `*.tex` file carries a header comment
naming the script and the CSV that generated its numbers.
