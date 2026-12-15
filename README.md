# How Much Code Context Does an LLM Need?

Data and code for the paper *How Much Code Context Does an LLM Need? Measuring and Optimizing Input-Token
Compression for Code Completion*.

The package contains FIM, a fill-in-the-middle benchmark of 588 Python programs with 200 covering test inputs
each, the eleven-strategy context ablation on four models, the two selection problems TMEB and EMTT with their
heuristics and exact MILP, the execution of every selected strategy combination, the constraint-aware selection
of β, and the comparison with LongCodeZip.

The experiment files were copied from the experiment directories on the project server; no experiment was
re-run for the release. `paper_values/` holds the tables and figure data as the paper prints them, computed from
those files by two scripts that call no model. `RELEASE_NOTES.md` lists the edits made after copying (path
placeholders, compression, the layout of this repository).

## Where to start

| You want | Go to |
|---|---|
| The benchmark itself | [`final_dataset/`](final_dataset/): 588 problems, one folder each |
| How the benchmark was built | [`dataset_pipeline/`](dataset_pipeline/): corpus filtering, mask construction, covering inputs, mutation testing |
| The 95 problems every model solves | [`common_dataset/`](common_dataset/) |
| A table, a figure or a number from the paper | [`paper_values/`](paper_values/) and the table under "Paper item to file" below |
| The execution environment and model settings | [`execution_environment/`](execution_environment/) |

## Layout

| Directory | Paper | Contents |
|---|---|---|
| `dataset_pipeline/` | Section 4.1, Figure 2 | Every stage of the construction: the filtering and masking scripts with their stage reports, the 1,212-program pool, problem statements, input generators, kept inputs, mutants and mutation scores, logs. |
| `final_dataset/` | Section 4.1 | The 588-problem FIM benchmark, self-contained. Each problem has the original and masked programs, the ground truth, the problem statement, the prompt, the input generator, 200 inputs with expected outputs, and its mutants with the mutation results. |
| `common_dataset/` | Section 4.4 | The common-solved set: the 95 problems that all four models solve with full context, with prompts, tests, the four baseline completions, and the evaluation scripts. |
| `baseline_results/` | Section 4.4, Table 2 | The four models' completions on all 1,212 pool programs, per-task verdicts on the 200 inputs, generation configs, determinism audits. |
| `dead_regions/` | Sections 4.1.2 and 10.3 | Coverage runs and classification of the 526 masked regions that never execute. |
| `ablation/` | Section 5, Tables 3 and 4 | Character-level ownership maps, the eleven ablated variants of every task, completions and verdicts on the common-solved set (`common95/`) and on each model's own solved set (`per_model/`), token counts, audits. |
| `execution_environment/` | Sections 4.2 and 7.3 | The execution environment, the per-model identifiers and decoding parameters, and the MILP and heuristic runtimes, as tables. |
| `optimization/` | Sections 6 and 7, Table 5 | TMEB and EMTT heuristics, the HiGHS MILP comparison, the 2,048-subset frontiers and the budget selection; `runtime/` holds the solver timing. |
| `empirical_validation/` | Sections 8.1 and 8.2, Table 6, Figure 4 | The 240 and 200 executed configurations: combined variants, completions, verdicts, token counts, audits. |
| `timeouts/` | Sections 8 and 8.1 | The per-unit timeout accounting behind the sensitivity analysis. |
| `beta_selection/` | Sections 6.4 and 8.3 | Algorithms 3 and 4 applied to the stored runs; no model calls. |
| `longcodezip/` | Section 8.4 | Library patches, calibrated retention rates, compressed programs, completions and verdicts; `beta71/` is the comparison at the 71-point budget across β. |
| `paper_values/` | Tables 2, 4, 5 and 6, Figures 3 and 4, the numbers quoted in the text | The tables and figure data as printed, derived from the folders above by `build_paper_values.py`, and `paper_numbers.csv`, which lists the numbers quoted in the paper next to the values recomputed by `check_paper_numbers.py`. |
| `MANIFEST.csv`, `CHECKSUMS.sha256` | | Path, size, SHA-256 and group of every file. |
| `RELEASE_NOTES.md` | | Provenance, redaction, what was left out, known residue. |

## Models and settings

| Key | Model | Serving |
|---|---|---|
| `qwen` | Qwen3-Coder-Next (Q8_0) | `llama-server` bundled with Ollama 0.34.4, four NVIDIA L40S GPUs, prompt cache disabled |
| `glm` | GLM-4.5-Air (Q5_K_M, `MichelRosselli/GLM-4.5-Air:Q5_K_M`) | same |
| `claude` | Claude Sonnet 4.6 (`claude-sonnet-4-6`) | Anthropic API |
| `gpt` | GPT-5.4-mini (`gpt-5.4-mini`) | OpenAI API |

All generations use temperature 0, a 32,768-token context and a 2,048-token output limit, with seed 42, top-k 1
and top-p 1 where the provider supports them. Each `configs/*.json` records the model identifier, the request
parameters, the client library and, for the local models, the server binary and model blob. Each
`generation/<family>/<set>/<task>/generation_metadata.json` records what was sent for that one request.

Programs are executed with Python 3.12.3, numpy 2.5.4, scipy 1.18.1, numba 0.68.1, networkx 3.7 and
sortedcontainers, `PYTHONHASHSEED=0`, one thread per numerical pool and an 8-second limit per input.

The strategies are numbered as in Table 3. File and folder names use the longer forms on the right.

| # | Paper | Name in the files |
|---|---|---|
| 01 | Imports | `01_no_import_statements` |
| 02 | Globals | `02_no_global_declarations` |
| 03 | Signatures | `03_no_function_class_signatures` |
| 04 | Conditionals | `04_no_conditional_headers` |
| 05 | Loops | `05_no_loop_headers` |
| 06 | I/O | `06_no_io_statements` |
| 07 | Control | `07_no_return_control_transfer` |
| 08 | Operations | `08_no_assignment_expression_operations` |
| 09 | Comments | `09_no_comments` |
| 10 | Blanks | `10_no_blank_lines` |
| 11 | Whitespace | `11_no_whitespace_formatting` |

---

## `dataset_pipeline/`: how FIM was built

The stages follow Figure 2.

```
dataset_pipeline/
  corpus_filtering_and_masking/   Phases "Corpus filtering" and "Mask construction"
    scripts/                      00_make_config.py ... 07_build_masked_tasks.py, pipeline_io.py
    reports/                      one report per stage (.json and .txt) with the surviving counts
    pipeline_config.json          thresholds: 100-500 lines, 10-20 line If/For/While masks, the eleven required strategies
  manifest.jsonl                  the 1,212 pool programs: CodeNet problem and submission, mask type, position, line counts
  tasks/<task>/                   original.py, masked.py, ground_truth.py, statement.txt, metadata.json, prompt.txt
  statements/                     official CodeNet statements, the 76 translations, translation_report.json
  seeds/                          CodeNet sample input and output per problem, problem time limits
  strategies/<pid>/               input generator written by Claude Opus 5.5 (strategy.py), raw responses, validation records
  inputs/<pid>/                   inputs.jsonl (kept inputs with the original program's output), summary.json
  mutation/<pid>/                 mutants/, results.json (first killing input per mutant), summary.json
  results/                        bench588_pids.txt, final588_tables.{md,json}
  logs/, pilot/, scripts/         run logs, pilot summaries, and the scripts of the covering-input phase
```

Stage counts (in `corpus_filtering_and_masking/reports/`): 3,286,314 `.py` files, 3,160,467 parse, 31,602
have 100 to 500 lines, 20,049 contain all eleven strategies, 13,272 have a valid mask, 13,041 keep all eleven
strategies after masking, 1,212 remain at one program per problem (the one-per-problem selection, script 03, ran last). The scripts numbered 08 and above of that
directory on the server belong to an earlier test-generation procedure that this benchmark does not use; they are
not included.

Covering-input phase, in `scripts/`: `extract_statements_1212.py`, `translate_statements_opus.py`,
`export_tasks_1212.py`, `build_prompts_1212.py`, `extract_seeds_1212.py`, `write_strategies_opus.py` with
`validate_strategy.py`, `gen_inputs_1212.py`, `mutation_score_1212.py`, then `generate_1212.py`,
`judge_1212.py` and `final_tables_588.py` for the baseline. `assemble_final_dataset.py` copies the 588 accepted
problems into `final_dataset/` and verifies them.

The funnel from 1,212 to 588 is in `results/final588_tables.md` and `logs/seed_check_all_venvprog.json`: 526
masks never execute, 86 programs fail in the execution environment, 4 generators fail validation, 8 problems
yield fewer than 200 qualifying inputs.

## `final_dataset/`: the FIM benchmark

```
final_dataset/
  manifest.jsonl                  one record per problem
  problem_ids.txt                 the 588 CodeNet problem ids
  problems/<task>/
    original.py                   the accepted CodeNet solution
    masked.py                     the same program with one [MASK] line
    ground_truth.py               the removed lines
    statement.txt, prompt.txt     the problem statement and the full-context prompt
    metadata.json                 mask type, position, line numbers, digests
    input_generator.py            EXAMPLES list and Hypothesis strategy
    inputs.jsonl                  200 inputs, each with expected_output and the masked lines it executes
    inputs_summary.json           draws, kept, rejected
    mutation/                     mutants/mNNN.py, results.json, summary.json
```

215 `If`, 216 `For` and 157 `While` masks; 179, 145 and 264 in the first, middle and last third of the program.
Replacing the `[MASK]` line of `masked.py` by `ground_truth.py` reproduces `original.py` byte for byte;
`python dataset_pipeline/scripts/assemble_final_dataset.py --verify` checks this and the 200 inputs of every
problem. A completion is correct when the completed program gives `expected_output` on all 200 inputs.

## `common_dataset/`: the common-solved set

The 95 problems solved by all four models (32 `If`, 34 `For`, 29 `While`).

```
common_dataset/
  dataset/tasks/<task>/           original.py, masked.py, ground_truth.py, prompt.txt, tests.json (the 200 inputs), metadata.json
  dataset/manifest.jsonl, provenance.json
  prompts/, manifest_with_prompts.jsonl
  baseline_generations/<family>/<task>/    the completion that solves the task
  configs/, scripts/              evaluate_kit.py, self_check.py, generate_*.py, evaluate_*.py, build_kit_bench95.py, token counting
```

`python common_dataset/scripts/self_check.py` re-evaluates the baseline completions and must report 95/95 for
every model. Each model's own solved set (205, 309, 200 and 161 problems) has the same layout under
`ablation/per_model/kits/<famN>/`.

## `baseline_results/`: the four models on the full benchmark

`generation/<family>/<task>/` holds the raw completion and request metadata for all 1,212 pool programs,
`judge/<family>/<task>/result.json` the agreement vector on the 200 inputs with `verdict_at_k` for
k = 5, 10, 20, 50, 100, 200, and `results/judge_<family>.jsonl` the same records in one file per model.
`results/final588_tables.md` gives Table 2, the verdict-at-k counts and the cross-model overlap.
`audits/` holds the determinism re-generations of the two local models.

## `ablation/`: one strategy removed at a time

```
ablation/
  common95/
    construction/        ownership/ (character-level ownership map per task), datasets/<variant>/<task>/ (ablated prompt
                         and visible code), manifests/, audits/, token_counts_v1/, scripts/, logs
    execution_run1/      run 1: generation/, evaluation/, results/ (ablation_results_long.jsonl, category_error_summary.csv, ...),
                         reports/, audits/, logs/, configs/, scripts/
    repetitions/         claude_gpt_rep02..rep10 and qwen_glm_rep02..rep05, each with the run-1 layout;
                         aggregate/ (per_run_category_counts.csv, per_run_overall.csv, category_stats.csv,
                         unit_verdicts.csv, repetition_report.txt)
    kit_repetitions/     the task kit used by the repetition runs
  per_model/
    kits/<famN>/         each model's own solved set, same layout as common_dataset/
    construction/<famN>/ same layout as common95/construction
    execution_run1/<famN>/
    combined/            per_model_category_summary.csv (Table 4, columns Own)
```

The per-unit record is `results/ablation_results_long.jsonl` of each execution directory: task, variant, model,
prompt digest, extracted completion, tests passed of 200, failure classification, the 200 per-input outcomes.

Runs stored for the common-solved set: five for Qwen and for GLM, ten for Claude and for GPT.
`repetitions/aggregate/per_run_category_counts.csv` has the count of every run. The Com columns of Table 4,
collected in `paper_values/table4_single_strategy.csv`, are:

| Model | Source of the correct counts |
|---|---|
| Qwen | Run 1. The five runs are identical. |
| GLM | Runs 2 to 5, which are identical. Run 1 was served with a different GPU layer placement and differs in six strategies; its total is the same, 743. |
| Claude, GPT | The mean over the ten runs (`repetitions/aggregate/category_stats.csv`, column `mean_correct`), printed in the paper rounded to whole problems. |

Each model's own solved set was run once (`per_model/execution_run1/`); it gives the Own columns of Table 4.

## `optimization/`: selecting combinations

```
optimization/
  common95/    inputs/ (<family>_strategy_inputs.csv: e_i and t_i per strategy)
               results/ (<family>_{tmeb,emtt}_heuristic_results.csv, selection, token and error matrices)
               milp/ (milp_vs_heuristic_all.csv: heuristic set, solver set, all optimal sets, agreement flags; milp_summary.json)
               frontier/ (all_subsets.csv: 2,048 subsets x 5 beta x 4 models; pareto_frontiers.csv; knees.csv)
               budget_selection/ (selected_budgets.json, tiers_reference_beta.csv, ...)
               scripts/, audits/, logs/
  per_model/   the same with N = 205/309/200/161 and the per-model grid
  runtime/     time_milp_vs_heuristic.py, runtime_milp_vs_heuristic.csv, runtime_env.json (Section 7.3)
```

The error model is E_β(S) = (1−β)·max e_i + β·Σ e_i with β ∈ {0, 0.4, 0.6, 0.8, 1}. Budgets and targets:
common-solved set E ∈ {5, 7, 11, 19, 41, 71} points and T ∈ {3, 7, 14, 18, 33, 48} %; own solved sets
E ∈ {5, 7, 16, 48, 80} points and T ∈ {5, 7, 13, 27, 42} %. The EMTT heuristic in the scripts is Marginal-Cost
Greedy Covering with the cleanup pass followed by an exchange pass; file and column names call it `EMTT2`, and
`milp_summary.json` also reports the variant without the exchange pass (`delete_only_*`).

## `empirical_validation/`: the selections executed

```
empirical_validation/
  common95/         selection/ (configurations.csv, unique_combinations.csv), datasets/<set>/<task>/, manifests/, configs/,
                    generation/<family>/<set>/<task>/, evaluation/<family>/<set>/results.jsonl,
                    results/ (<family>_final_results_{tmeb,emtt}.csv, empirical_error_per_configuration.csv,
                              summary_final_tables.json), results_asrun/, token_counts/, audits/, logs/, scripts/
  per_model/<famN>/ the same layout
  scripts/          canonize_singletons.py
```

A selection of one strategy is the same prompt as the ablation variant, so `results/` gives it the ablation
value (column `Source`: "ablation run"), and `results_asrun/` keeps the value measured when the set was executed
again. Selections of several strategies carry their measured value in both.

Timeouts: units with no passing input are probed on their first input on the idle machine, units with a partial
timeout are re-evaluated with fewer parallel evaluators, and the rest keep their verdict and count as failures.
`timeouts/overview/` has one row per unit with this history.

## `beta_selection/`, `longcodezip/`, `timeouts/`, `dead_regions/`

* `beta_selection/scripts/beta_selection_bench95_{tmeb,emtt}.py <family>` write
  `results/<family>/{candidates,chosen}_paper_grid.csv` and the `emtt_*` equivalents from the stored failure sets.
* `longcodezip/library_patches/` applies to LongCodeZip commit 617a30b4 (https://github.com/YerbaPage/LongCodeZip).
  `common95/selection/` has the matched targets and calibrated rates, `common95/results/` the error and token
  tables, `beta71/analysis/lcz71_beta_pairs.csv` the twenty pairs at the 71-point budget. The scorer,
  Qwen2.5-Coder-7B-Instruct, is downloaded by the library.
* `timeouts/e16/analysis/timeout_bounds_e16.csv` gives the bounds at the 16-point budget;
  `timeouts/overview/analysis/timeouts_overview.json` the counts for both studies.
* `dead_regions/results/` has `dead_regions.csv` (one row per region with its cause), `dead_code_prevalence.json`,
  `set_comparison.json` and `ast_exact_summary.json`.

## `paper_values/`: the paper's tables, figure data and quoted numbers

```
paper_values/
  build_paper_values.py                 writes the table and figure files below from the stored runs
  check_paper_numbers.py                recomputes the numbers quoted in the text; writes paper_numbers.csv
  table2_baseline_accuracy.csv          Table 2
  table4_single_strategy.csv            Table 4 (Err% and Tok%, Com and Own), with the counts behind each value
  table4_baseline_tokens.csv            baseline token counts and aggregate errors of Section 5.3
  table5_heuristic_vs_milp.csv          Table 5
  table6_empirical_validation.csv       Table 6
  selections_common_solved.csv          the 240 configurations: strategies, predicted and measured error and tokens
  selections_own_solved.csv             the 200 configurations
  figure3_selection_results.csv         the points of Figure 3
  figure4_measured_minus_predicted.csv  the points of Figure 4
  section83_beta_selection.csv          the 48 selections of the constraint-aware rules
  section84_longcodezip_pairs.csv       the 24 matched pairs
  paper_numbers.csv                     every checked number: where it is quoted, printed value, recomputed value, source
```

`python paper_values/build_paper_values.py && python paper_values/check_paper_numbers.py` regenerates all of it
with the Python standard library. `paper_values/README.md` states the conventions.

---

## Paper item to file

| Paper | File |
|---|---|
| Figure 2, Section 4.1.1 counts | `dataset_pipeline/corpus_filtering_and_masking/reports/` |
| Section 4.1.2: funnel 1,212 to 588, mutation score, inputs | `dataset_pipeline/results/final588_tables.md` |
| Section 4.1.2 and Data Availability: agreement of each original program with the CodeNet sample output | `dataset_pipeline/logs/seed_check_all_venvprog.json`; `seed_check_*` in `dataset_pipeline/results/final588_tables.json` |
| Section 4.1.2: the 526 masks that never execute; Section 10.3 | `dead_regions/results/`, `dead_regions/analysis/text_numbers.json` |
| Section 4.2: environment, model identifiers, decoding parameters | `execution_environment/README.md`; the `configs/` folder of each experiment |
| Table 2, Section 4.4 | `paper_values/table2_baseline_accuracy.csv`; `baseline_results/results/final588_tables.md`, `judge_<family>.jsonl` |
| Table 3, Section 5.1 | `ablation/common95/construction/ownership/`, `scripts/` |
| Section 5.2 audits | `ablation/common95/construction/audits/` |
| Table 4 as printed | `paper_values/table4_single_strategy.csv` |
| Table 4, the runs behind it | `ablation/common95/execution_run1/results/category_error_summary.csv` (run 1), `ablation/common95/repetitions/aggregate/per_run_category_counts.csv`, `category_stats.csv`; `ablation/per_model/combined/per_model_category_summary.csv` |
| Table 4, token shares | `ablation/*/construction/**/token_counts_v1/` |
| Section 6.5 | `optimization/*/frontier/`, `optimization/*/budget_selection/` |
| Figure 3, Section 6.6 | `paper_values/figure3_selection_results.csv`, `selections_common_solved.csv`, `selections_own_solved.csv` |
| Table 5, Section 7.2 | `paper_values/table5_heuristic_vs_milp.csv`; `optimization/*/milp/milp_vs_heuristic_all.csv`, `milp_summary.json` |
| Section 7.3 | `execution_environment/README.md`, `optimization/runtime/runtime_milp_vs_heuristic.csv` |
| Table 6, Figure 4, Sections 8.1 and 8.2 | `paper_values/table6_empirical_validation.csv`, `figure4_measured_minus_predicted.csv`, `selections_*.csv` |
| The executed sets and their per-unit records | `empirical_validation/*/results_asrun/`, `evaluation/` |
| Section 8.1, timeouts | `timeouts/overview/analysis/timeouts_overview.json`, `timeouts/e16/analysis/timeout_bounds_e16.csv` |
| Section 8.3 | `paper_values/section83_beta_selection.csv`; `beta_selection/results/<family>/chosen_paper_grid.csv`, `emtt_chosen_paper_grid.csv` |
| Section 8.4 | `paper_values/section84_longcodezip_pairs.csv`; `longcodezip/common95/results/`, `longcodezip/beta71/analysis/lcz71_beta_pairs.csv` |
| Numbers quoted in Sections 4 to 10 | `paper_values/paper_numbers.csv` |

Two sets of error rates are in use for Claude and GPT on the common-solved set. Table 4 prints whole problems (the
ten-run mean rounded to a whole problem), and Table 6, Figures 3 and 4 and Sections 6.6, 8.1 and 8.2 use those
rates; `paper_values/` holds them. The budget grid of Section 6.5, the MILP comparison of Section 7, the β selection
of Section 8.3 and the LongCodeZip comparison of Section 8.4 were computed from the unrounded ten-run means, as
stored under `optimization/common95/`, `beta_selection/` and `longcodezip/`. Qwen and GLM have whole-number counts
in both. The own solved sets have one set of rates.

Scripts, logs and a few column values were written for an earlier technical report and number its sections. They
map to the paper as follows: 1 is Section 4; 2 is Section 5; 3 and 4 are Sections 6 and 7; 5 is Sections 8.1 and
8.2; 6 and 9 are Section 8.3; 7 and 10 are Section 8.4; 8 and 12 are the timeout analysis of Section 8.1; 11 is
Sections 4.1.2 and 10.3. "Table 10" in those files is the common-solved half of Table 4. File and column names
call the EMTT heuristic `EMTT2` or `EMTT_2`.

## Using the package

**Verify the download.** `sha256sum -c CHECKSUMS.sha256 | grep -v ': OK$'` prints nothing when every file is
intact.

**Compressed files.** Seventeen files larger than 40 MB are gzip-compressed and carry the `.gz` suffix;
`CHECKSUMS.sha256` lists them in compressed form. `find . -name '*.gz' -exec gunzip -k {} +` restores all of
them; scripts expect the uncompressed name. They are `ablation_results_long.jsonl.gz` in
`ablation/common95/execution_run1/results/`, in the repetition runs `claude_gpt_rep05`, `claude_gpt_rep07` and
`qwen_glm_rep02..05`, and in `ablation/per_model/execution_run1/<famN>/results/`;
`ablation/per_model/construction/claude309/ownership/baseline_ownership.jsonl.gz`; and the 200 long inputs of
problem p03230 in `dataset_pipeline/inputs/p03230/inputs.jsonl.gz`,
`final_dataset/problems/task_000764_p03230/inputs.jsonl.gz` and
`ablation/per_model/kits/{claude309,glm161,gpt200}/dataset/tasks/task_000764_p03230/tests.json.gz`.

**Re-evaluate a stored completion.** Take the masked program and the 200 inputs from `final_dataset/` or
`common_dataset/dataset/tasks/<task>/`, the raw completion from the `generation/` folder of the experiment, and
the extraction and splicing rules in `common_dataset/scripts/common_kit.py` and `evaluate_kit.py`. The
`evaluate_*_v1.py` scripts of each experiment use the same rules.

**Re-run the optimization.** These need Python 3 with pandas and numpy, and `highspy` for the MILP.

```
python optimization/common95/scripts/run_heuristics_bench95.py
python optimization/common95/scripts/milp_bench95.py
python optimization/common95/scripts/frontier_bench95.py
python optimization/common95/scripts/select_budgets_bench95.py
python beta_selection/scripts/beta_selection_bench95_tmeb.py qwen
```

The scripts carry the server paths (see "Paths inside the scripts"). `paper_values/build_paper_values.py` and
`check_paper_numbers.py` use repository paths and run as they are.

**Regenerate completions.** The `generate_*.py` scripts call the models with the stored configs. They need
`ANTHROPIC_API_KEY` and `OPENAI_API_KEY`, or a `llama-server` instance of the quantised local models with the
prompt cache disabled (`--no-cache-prompt --cache-ram 0`). The local models are deterministic only for a fixed
GPU layer placement; the `audits/determinism*` files document the passes that were run.

**Paths inside the scripts.** Scripts, configs, manifests and logs contain the absolute paths of the server.
The project directory is replaced by `<SERVER_ROOT>`, its parent by `<SERVER_PARENT>` and the home directory by
`/home/<user>`. To run a script in place, point `<SERVER_ROOT>` at a directory holding the server-named
directories, for example symbolic links to the paths below.

| Server directory | Repository path |
|---|---|
| `<SERVER_PARENT>/dataset/` (scripts 00 to 07, reports, config) | `dataset_pipeline/corpus_filtering_and_masking/` |
| `benchmark_1212_v1/` | `dataset_pipeline/`, with `generation/`, `judge/`, `configs/`, `audits/`, `results/judge_*.jsonl` and the generation and judging logs under `baseline_results/` |
| `common_solved_kit_bench95/` | `common_dataset/` |
| `common_solved_kit_bench95_reps/` | `ablation/common95/kit_repetitions/` |
| `ablation_dataset_bench95/` | `ablation/common95/construction/` |
| `ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/` | `ablation/common95/execution_run1/` |
| `ablation_dataset_bench95/rq1_bench95_ablation_execution_rep02..10/` | `ablation/common95/repetitions/claude_gpt_rep02..10/` |
| `ablation_dataset_bench95/rq1_bench95_ablation_execution_local_rep02..05/` | `ablation/common95/repetitions/qwen_glm_rep02..05/` |
| `ablation_dataset_bench95/repetition_results_v1/` | `ablation/common95/repetitions/aggregate/` |
| `solved_kit_bench_<famN>/` | `ablation/per_model/kits/<famN>/` |
| `ablation_dataset_bench_<famN>/` | `ablation/per_model/construction/<famN>/` |
| `ablation_dataset_bench_<famN>/rq1_bench_<famN>_ablation_execution_v1/` | `ablation/per_model/execution_run1/<famN>/` |
| `ablation_dataset_per_model_results_bench/` | `ablation/per_model/combined/` |
| `heuristics_bench95_v1/`, `heuristics_permodel_bench_v1/` | `optimization/common95/`, `optimization/per_model/` |
| `empirical_bench95_v1/`, `empirical_bench_<famN>_v1/` | `empirical_validation/common95/`, `empirical_validation/per_model/<famN>/` |
| `longcodezip_v1/`, `longcodezip_bench95_v1/`, `longcodezip_bench95_beta71_v1/` | `longcodezip/library_patches/`, `longcodezip/common95/`, `longcodezip/beta71/` |

## Licence and attribution

The programs are derived from Project CodeNet (IBM, CDLA-Permissive-2.0); the problem statements are those
distributed with CodeNet. Model completions are released under the terms of
the respective providers. The code and data of this package are released under CC BY 4.0 (see `LICENSE`).

## Citation

See `CITATION.cff`.
