# How Much Code Context Does an LLM Need?

Reproducibility package for the paper *How Much Code Context Does an LLM Need?*: a 588-problem
fill-in-the-middle (FIM) Python benchmark with differential-testing oracles, an eleven-category context
ablation on four code models, two context-selection problems (TMEB and EMTT) solved by greedy heuristics and
an exact MILP, frontier-based budget selection, empirical validation of the selected strategies, budget-aware
selection of the error-model parameter β, and a comparison with LongCodeZip.

Everything in this repository is released material: the files were copied from the experiment roots on the
project server without re-running, re-fitting or recomputing anything. Every number in the paper can be
traced to a file here.

## Contents at a glance

| Directory | Paper section | What is in it |
|---|---|---|
| `benchmark/` | 1 | The 1,212-program pool, the 588-problem benchmark, input generators, kept inputs with expected outputs, mutants and mutation scores, oracle tiers, the four models' completions and per-task verdicts. |
| `ablation/` | 2 | The eleven-category ownership maps and atomic ablation datasets, run 1 on the 95 common-solved problems (`common95/`) and on each model's own solved set (`per_model/`), the 13 repetition runs, token counts, audits. |
| `optimization/` | 3, 4, Appendix | TMEB and EMTT heuristics, the HiGHS MILP comparison, the exhaustive 2,048-subset frontiers and the budget-selection rule, for the common set and per model; `runtime/` holds the MILP-versus-heuristic timing of the appendix. |
| `empirical_validation/` | 5 | The 240 (common) and 200 (per model) executed configurations: combined ablation datasets, completions, per-task verdicts, token counts, audits. `results/` carries the single-strategy convention of the paper, `results_asrun/` the values as executed (see RELEASE_NOTES, "Single-strategy convention"). |
| `beta_selection/` | 6, 9 | Budget-aware selection of β from the stored runs, for TMEB (Section 6) and EMTT (Section 9); no model calls. |
| `longcodezip/` | 7, 10 | The LongCodeZip library patches, calibrated retention rates, compressed programs, completions and verdicts (`common95/`), and the 71 pp comparison across β (`beta71/`). |
| `timeouts/` | 8, 12 | The unresolved-timeout bounds behind the 16 pp exceedances (`e16/`) and the per-unit timeout accounting of both empirical studies (`overview/`); derived from stored records, no model calls. |
| `dead_regions/` | 11 | Coverage runs and classification of the 526 masked regions that never execute, dead-code prevalence in the benchmark, AST-exact proxy. |
| `heldout/` | 13 | Held-out validation: the common-95 TMEB selections and LongCodeZip rates applied unchanged to each model's remaining solved problems (110 / 214 / 105 / 66 tasks); combined datasets, compressed programs, completions, verdicts, token counts, audits. |
| `paper_artifacts/` | all | Every table (`.tex`) and figure (`.pdf`) of the paper as generated, and the scripts that generated them. |
| `MANIFEST.csv`, `CHECKSUMS.sha256` | | Path, size, SHA-256 and group of every file; verify with `sha256sum -c CHECKSUMS.sha256`. |
| `RELEASE_NOTES.md` | | Provenance, what was intentionally left out and why, model identities. |

## The models and the generation settings

| Family key | Model | How it was served |
|---|---|---|
| `qwen` | Qwen3-Coder-Next (Q8_0) | `llama-server` bundled with Ollama 0.34.4, launched directly on four L40S GPUs, prompt cache disabled |
| `glm` | GLM-4.5-Air (Q5_K_M, `MichelRosselli/GLM-4.5-Air:Q5_K_M`) | same |
| `claude` | Claude Sonnet 4.6 | Anthropic API |
| `gpt` | GPT-5.4-mini | OpenAI API |

All generations use temperature 0, seed 42, top-k 1 and top-p 1 where the provider supports them, a
32,768-token context and a 2,048-token output limit. Every `configs/*.json` file records the model identifier,
the exact request parameters, the client library and, for the local models, the server binary and model blob.
Every `generation/<family>/<set>/<task>/generation_metadata.json` records the parameters that were actually
sent, the prompt digest and the timing of that one request.

## Program execution environment

Every program execution in the study (generator validation, input drawing, mutation, judging, ablation
evaluation) used one dedicated interpreter: Python 3.12.3 with numpy 2.5.4, scipy 1.18.1, numba 0.68.1,
networkx 3.7 and sortedcontainers, `PYTHONHASHSEED=0`, all numerical thread pools limited to one thread, an
8-second limit per input. Re-evaluations that must reproduce the stored verdicts byte for byte should use the
same versions.

---

## 1. `benchmark/` — the 588-problem differential-testing benchmark

Built from Project CodeNet Python submissions (one program per problem, 100–500 lines, one masked `if`, `for`
or `while` statement of 10–20 lines). The pool has 1,212 programs; 588 of them received an accepted input
generator whose inputs execute the masked lines and 200 kept inputs, and form the benchmark.

| Path | Contents |
|---|---|
| `manifest.jsonl` | One record per pool task: CodeNet problem id, masked node type, mask position, line counts. |
| `prompts_manifest.jsonl` | Prompt text digest and token counts per task. |
| `tasks/<task>/` | `original.py`, `masked.py` (one `[MASK]` block), `ground_truth.py`, `statement.txt`, `metadata.json`, `prompt.txt`. |
| `statements/` | The official CodeNet problem statements (`codenet_statements_1212_en.jsonl`), the 76 translations and `translation_report.json`. |
| `seeds/` | The CodeNet sample input/output per problem and the problem time limits. |
| `strategies/<pid>/` | The input generator written by Claude Opus 5.5: `strategy.py` (an `EXAMPLES` list and a Hypothesis strategy), the raw model responses, `record.json` and the validation records (`validation*.json`). |
| `inputs/<pid>/` | `inputs.jsonl`: the kept inputs with the original program's expected output (200 per benchmark problem); `summary.json`: draws, kept, rejected, covering counts. |
| `mutation/<pid>/` | `mutants/mNNN.py` (up to 30 mutants of the masked region), `results.json` (first killing input per mutant), `summary.json` (mutation score). |
| `generation/<family>/<task>/` | `raw_completion.txt` and `generation_metadata.json` for all 1,212 pool tasks and four models. |
| `judge/<family>/<task>/` | `result.json` (best extraction variant, the 200-input agreement vector, `verdict_at_k` for k = 5, 10, 20, 50, 100, 200, timeout rechecks) and the spliced solution program. |
| `results/` | `judge_<family>.jsonl` (rebuilt from the per-task files), `bench588_pids.txt` (the 588 problem ids), `final588_tables.json` and `.md` (every number of Section 1). |
| `logs/seed_check_all_venvprog.json` | The oracle-tier classification of every pool problem (sample reproduced, runs but differs, raises, no sample). |
| `audits/` | Determinism re-generations of the local models on the idle server. |
| `pilot/`, `configs/`, `scripts/` | Pilot summaries, per-model generation configs, and the pipeline scripts (statement extraction and translation, strategy writing and validation, input drawing, mutation scoring, generation, judging, tables). |

Pipeline order (all in `benchmark/scripts/`): `extract_statements_1212.py` → `translate_statements_opus.py` →
`export_tasks_1212.py` → `build_prompts_1212.py` → `extract_seeds_1212.py` → `write_strategies_opus.py` +
`validate_strategy.py` → `gen_inputs_1212.py` → `mutation_score_1212.py` → `generate_1212.py` →
`judge_1212.py` → `final_tables_588.py`.

## 2. `ablation/` — single-category context ablation

Eleven mutually exclusive categories partition the visible code: 01 import statements, 02 global
declarations, 03 function/class signatures, 04 conditional headers, 05 loop headers, 06 I/O statements,
07 return/control transfer, 08 assignment/expression operations, 09 comments, 10 blank lines, 11 whitespace
formatting. One category is removed at a time; the completion is judged against the *original* program on the
200 inputs.

```
ablation/
  common95/                      the 95 problems solved by all four models
    kit/                         the frozen task kit: dataset/tasks/<task>/ (original, masked, ground truth, tests.json
                                 with the 200 inputs, metadata), prompts/, manifest_with_prompts.jsonl (digests),
                                 baseline_generations/<family>/<task>/, configs/, scripts/ (evaluate_kit.py, self_check.py,
                                 generate_*.py, evaluate_*.py, build_kit_bench95.py, token counting)
    construction/                ownership/ (character-level ownership map per task, carve-outs), datasets/<variant>/<task>/
                                 (ablated prompt and visible code), manifests/, audits/ (mutual exclusivity, isolation, source
                                 integrity), token_counts_v1/ (per-category token shares with each model's own tokenizer),
                                 scripts/ and the construction logs
    execution_run1/              run 1: generation/<family>/<variant>/<task>/, evaluation/<family>/<variant>/summary.json,
                                 results/ (ablation_results_long.jsonl = one record per unit with the per-input outcomes,
                                 category_error_summary.csv, failure_modes.csv, token_reduction_vs_error.csv, ...),
                                 reports/, audits/ (preflight, generation and evaluation integrity, determinism,
                                 baseline reproduction), logs/chain.log (timeline, timeout triage), configs/, scripts/
    repetitions/                 claude_gpt_rep02..rep10 (nine further Claude/GPT runs) and qwen_glm_rep02..rep05 (four
                                 further Qwen/GLM runs), each with the run-1 layout plus baseline_generation/;
                                 aggregate/ (per_run_overall.csv, category_stats.csv, unit_verdicts.csv, unit_flip_summary.csv,
                                 repetition_report.txt)
    kit_repetitions/             the kit copy used by the repetition runs, with the regenerated-baseline screening results
  per_model/                     each model's own solved set: qwen205, claude309, gpt200, glm161
    kits/<famN>/                 same layout as common95/kit
    construction/<famN>/         same layout as common95/construction
    execution_run1/<famN>/       same layout as common95/execution_run1
    combined/                    per_model_category_summary.csv, per_model_ablation_table.tex, per_model_failure_modes.tex,
                                 per_model_ablation_report.txt
```

The authoritative per-unit record is `results/ablation_results_long.jsonl` of each execution root: task,
variant, model, prompt digest, extracted completion, tests passed of 200, failure classification, the 200
per-input outcomes, timing. The paper's Table 10 uses run 1 for Qwen, run 2 for GLM and the 10-run means for
Claude and GPT (`repetitions/aggregate/`).

## 3–4. `optimization/` — strategy selection and budgets

```
optimization/
  common95/   inputs/ (<family>_strategy_inputs.csv: e_i and t_i per category; instance_data.json with the per-run counts)
              results/ (<family>_{tmeb,emtt}_heuristic_results.csv and the selection, token and error matrices)
              milp/ (milp_vs_heuristic_all.csv: heuristic set, solver set, all optimal sets and agreement flags for the
                     240 configurations; milp_summary.json)
              frontier/ (all_subsets.csv: the 2,048 subsets x 5 beta x 4 models; pareto_frontiers.csv; knees.csv)
              budget_selection/ (selected_budgets.json, tiers_reference_beta.csv, sensitivity_other_betas.csv,
                                 solutions_at_selected_budgets.csv, heuristics_on_selected_grid.csv)
              scripts/ (build_inputs_bench95.py, run_heuristics_bench95.py, milp_bench95.py, frontier_bench95.py,
                        select_budgets_bench95.py), audits/, logs/
  per_model/  the same, with N = 205/309/200/161 and the per-model grid (scripts ported with the per-model N)
```

The error model is E_β(S) = (1−β)·max_i e_i + β·Σ_i e_i over the removed categories S, with
β ∈ {0, 0.4, 0.6, 0.8, 1}. TMEB (Ceiling-Sweep Greedy) maximises the token reduction under an error budget E;
EMTT₂ (delete-only greedy plus a swap pass) minimises the error under a token target T. The MILP uses HiGHS
through `highspy`. Budgets: common set E ∈ {5, 7, 11, 19, 41, 71} pp and T ∈ {3, 7, 14, 18, 33, 48} %;
per model E ∈ {5, 7, 16, 48, 80} pp and T ∈ {5, 7, 13, 27, 42} %.

## 5. `empirical_validation/` — the selected strategies executed

```
empirical_validation/
  common95/            selection/ (configurations.csv: the 240 configurations; unique_combinations.csv; model_subsets.json)
                       datasets/<set>/<task>/ (combined prompt and visible_code_ablated.py), manifests/, configs/
                       generation/<family>/<set>/<task>/ (raw completion + metadata)
                       evaluation/<family>/<set>/results.jsonl (one record per unit, per-input outcomes) and summary.json
                       results/ (empirical_error_per_configuration.csv, empirical_error_per_subset.csv,
                                 <family>_final_results_{tmeb,emtt}.csv, summary_final_tables.json; single-strategy
                                 convention, with a Source column: "ablation run" or "re-executed")
                       results_asrun/ (the same files with every set at its re-executed value)
                       token_counts/, audits/, logs/ (generation and evaluation chains, timeout triage and recheck lists),
                       scripts/, figures/, tables/
  per_model/<famN>/    the same layout; results/first_pass_*.csv and logs/first_pass_final_counts.txt keep the verdicts
                       before the timeout recheck, logs/recheck_*.log the per-unit rechecks
  scripts/             canonize_singletons.py: rewrites results_asrun/ into results/ (a single-category set takes the
                       value of the Section 2 ablation table; multi-category sets keep their measured value)
```

A single-category set is byte-identical to the corresponding ablation variant, so the paper reports one value for it
everywhere (the Section 2 ablation value); the re-executed value of the same set is kept in `results_asrun/` and the
difference (GPU layer placement for the local models, unresolved timeouts in the per-model study) is discussed in the paper.

Timeouts were handled in three steps everywhere: units with no passing input are probed on their first input
on the idle machine; units with a partial timeout are fully re-evaluated with fewer parallel evaluators; the
remaining timeouts keep their verdict, so every empirical error is an upper bound. The logs record each step.

## 6. `beta_selection/` — budget-aware selection of β

`scripts/beta_selection_bench95_tmeb.py <family>` reads the Section 2, 3 and 5 artefacts and writes
`results/<family>/{candidates,chosen}_paper_grid.csv`, the fine-grid variant (β in steps of 0.1),
`failure_sets.csv` and `summary.json`. `scripts/beta_selection_bench95_emtt.py <family>` does the same for EMTT
(Section 9) and writes `results/<family>/emtt_{candidates,chosen}_{paper,fine}_grid.csv` and `emtt_summary.json`.
No model was called for these sections.

## 7. `longcodezip/` — comparison with LongCodeZip

```
longcodezip/
  library_patches/   PATCH_forcekeep_v2.diff (keep the chunk and lines around [MASK]), PATCH_return4.diff,
                     PORT_transformers5.diff, the original __init__.py and the pilot scripts; apply to LongCodeZip
                     commit 617a30b4 (https://github.com/YerbaPage/LongCodeZip)
  common95/          selection/ (matched_rates_tmeb_bench95.csv: the 24 model-budget targets; calibrated_rates_<family>.csv;
                     curve_<family>.csv; lcz_configurations.csv), compression/ (per-configuration scorer logs, trials),
                     datasets/<config>/<task>/ (visible_code_compressed.py, prompt.txt, lcz_result.json),
                     datasets_trials/ (every calibration trial), manifests/, configs/, generation/, evaluation/ (results.jsonl,
                     summary.json per family and configuration), results/ (lcz_error_per_configuration.csv,
                     lcz_error_by_mask_type.csv, lcz_tokens_per_configuration.csv, lcz_tokens_long.csv), audits/, logs/, scripts/
  beta71/            Section 10: the same layout for the sixteen configurations lcz_<family>_b71_beta<00|06|08|10>
                     (one per model and β at the 71 pp budget; the β = 0.4 pairs are those of common95/). selection/
                     holds the sixteen targets, compression/ the calibration trials, results/ the error and token tables,
                     analysis/lcz71_beta_pairs.csv the twenty pairs of the paper, scripts/ the port and the table generator.
```

The scorer is Qwen2.5-Coder-7B-Instruct (not included; downloaded from Hugging Face by the library).

## 8 and 12. `timeouts/` — execution timeouts

```
timeouts/
  e16/        Section 8: scripts/timeout_bounds_e16.py reads the per-model results and recheck lists and writes
              analysis/timeout_bounds_e16.{csv,json} (lower and upper bounds of the sixteen 16 pp configurations)
  overview/   Section 12: scripts/extract_units.py (run on the server) writes server/results/units_{common95,permodel}.csv,
              one row per evaluated unit with its timeout history (first-input probe, pass 1, pass 2);
              scripts/timeouts_overview.py aggregates them into analysis/timeouts_overview.{json,csv}
```

## 11. `dead_regions/` — the 526 masked regions that never execute

```
dead_regions/
  scripts/    run_w7.sh (driver), draw_inputs.py and run_cov.py (inputs and line coverage of the original programs),
              classify_dead_regions.py, refine.py, compare_sets.py, dead_code_prevalence.py, ast_exact_proxy.py,
              write_section_w7.py (table generator)
  cov/<pid>/  inputs.json and coverage.json of every program whose masked region never executed
  results/    dead_regions.csv (one row per region with its cause), refinements.{csv,json}, set_comparison.json,
              dead_code_prevalence.{csv,json}, ast_exact_<family>.csv and ast_exact_summary.json
  logs/
```

## 13. `heldout/` — held-out validation

```
heldout/
  <famN>/            one root per model (qwen205, claude309, gpt200, glm161), the layout of empirical_validation/per_model/<famN>/:
                     selection/ (heldout_task_ids.txt: the model's solved problems outside the common 95; configurations.csv: the 24
                     model-budget configurations with their source: new run, reused Section 5.2 run, Section 2.2 ablation value, or
                     empty selection; frozen_rates_<family>.csv: the LongCodeZip rates frozen from longcodezip/common95/), datasets/<set>/<task>/
                     (combined prompt and visible_code_ablated.py for the newly executed TMEB sets; visible_code_compressed.py, prompt.txt and
                     lcz_result.json for the six LongCodeZip configurations lcz_<family>_bXX), compression/ (scorer logs at the frozen rates),
                     manifests/, configs/, generation/, evaluation/<family>/<set>/results.jsonl, token_counts/, audits/, logs/, scripts/
  reference/         heldout_units.csv (one row per executed held-out unit with its timeout history), reference_units.csv and
                     reference_tokens.csv (the Section 2.2 and Section 5.2 units and token counts restricted to the held-out tasks, used for
                     the single-category and reused configurations), extract scripts
  analysis/          heldout_pairs.csv (the 24 pairs: in-sample and held-out error and reduction of both methods), heldout_summary.json
  scripts/           build, frozen-rate compression, manifests, chains, analysis and the table generator
```

Only the multi-category TMEB selections not already executed on the model's own set in Section 5.2 were run here (1,419 units);
the six LongCodeZip configurations per model were compressed at the frozen rates and run on every held-out task (2,970 units).
Single-category selections take their held-out value from the Section 2.2 ablation and reused selections from the Section 5.2 run,
restricted to the held-out tasks; nothing was re-executed.

## Appendix. `optimization/runtime/`

`time_milp_vs_heuristic.py` timed the HiGHS MILP against the two heuristics on the Section 3 instances
(`runtime_milp_vs_heuristic.csv`, environment in `runtime_env.json`); `make_runtime_table.py` writes the appendix table.

## `paper_artifacts/`

`tables/` holds every `\input` table of the paper as generated, `figures/` every figure, and `generators/`
the scripts that produced them from the `results/` files of the directories above (they were run on a laptop
copy of those files and carry the laptop paths; the mapping is one line per script).

---

## How to use the package

### Verify the download

```
sha256sum -c CHECKSUMS.sha256 | grep -v ': OK$'      # prints nothing when every file is intact
```

### Compressed files

Seventeen files larger than 40 MB were gzip-compressed so that the package stays within GitHub's per-file limit;
they carry the `.gz` suffix and `CHECKSUMS.sha256` lists them in compressed form. Decompress in place with
`gunzip -k <file>.gz` (or `find . -name '*.gz' -exec gunzip -k {} +` for all of them). They are:

* `ablation/common95/execution_run1/results/ablation_results_long.jsonl.gz` and the same file in the repetition
  runs `claude_gpt_rep05`, `claude_gpt_rep07` and `qwen_glm_rep02..05` (the other repetition copies are below the threshold and uncompressed);
* `ablation/per_model/execution_run1/<famN>/results/ablation_results_long.jsonl.gz` for the four models;
* `ablation/per_model/construction/claude309/ownership/baseline_ownership.jsonl.gz`;
* `ablation/per_model/kits/{claude309,glm161,gpt200}/dataset/tasks/task_000764_p03230/tests.json.gz` (151 MB each
  uncompressed; the 200 kept inputs of problem p03230 are long);
* `benchmark/inputs/p03230/inputs.jsonl.gz`.

Scripts that read these files expect the uncompressed name.

### Look up a number from the paper

* Section 1 tables: `benchmark/results/final588_tables.md` (human readable) and `.json`.
* Section 2 tables: `ablation/common95/execution_run1/results/category_error_summary.csv`,
  `ablation/common95/repetitions/aggregate/category_stats.csv`, `ablation/per_model/combined/per_model_category_summary.csv`.
* Sections 3–4: `optimization/*/results/`, `optimization/*/milp/milp_vs_heuristic_all.csv`, `optimization/*/budget_selection/`.
* Section 5: `empirical_validation/*/results/`.
* Section 6: `beta_selection/results/<family>/chosen_paper_grid.csv`.
* Section 7: `longcodezip/common95/results/`.
* Section 8: `timeouts/e16/analysis/timeout_bounds_e16.csv`.
* Section 9: `beta_selection/results/<family>/emtt_chosen_paper_grid.csv`.
* Section 10: `longcodezip/beta71/analysis/lcz71_beta_pairs.csv` and `longcodezip/beta71/results/`.
* Section 11: `dead_regions/results/dead_regions_summary.json`, `dead_code_prevalence.json`, `ast_exact_summary.json`.
* Section 12: `timeouts/overview/analysis/timeouts_overview.json`.
* Section 13: `heldout/analysis/heldout_pairs.csv` and `heldout_summary.json`.
* Appendix: `optimization/runtime/runtime_milp_vs_heuristic.csv`.
* Every table of the paper, as a `.tex` file: `paper_artifacts/tables/`.

### Re-evaluate a stored completion

A completion is correct when, spliced into the masked program by the unified extractor, it reproduces the
original program's output on all 200 inputs. Everything needed is stored:

1. the prompt and the masked program (`ablation/common95/kit/dataset/tasks/<task>/masked.py`, or the ablated
   variant under `construction/datasets/`),
2. the 200 inputs with expected outputs (`.../tasks/<task>/tests.json`, the same inputs as `benchmark/inputs/<pid>/inputs.jsonl`),
3. the raw completion (`.../generation/<family>/<set>/<task>/raw_completion.txt`),
4. the extraction and splicing rules (`ablation/common95/kit/scripts/common_kit.py` and `evaluate_kit.py`; the
   execution roots' `scripts/evaluate_*_v1.py` use the same rules through their `*_kit_v1.py` module).

`python ablation/common95/kit/scripts/self_check.py` re-evaluates the baseline generations of the kit and must
report 95/95 for every model with the execution environment above.

### Re-run the optimisation

```
python optimization/common95/scripts/run_heuristics_bench95.py     # TMEB / EMTT on the stored inputs
python optimization/common95/scripts/milp_bench95.py               # needs highspy
python optimization/common95/scripts/frontier_bench95.py           # 2,048-subset enumeration
python optimization/common95/scripts/select_budgets_bench95.py
python beta_selection/scripts/beta_selection_bench95_tmeb.py qwen  # budget-aware beta
```

These scripts need only Python 3 with pandas/numpy (and `highspy` for the MILP).

### Regenerate completions

The `generate_*.py` scripts of each root call the models with the stored configs. They need API keys
(`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`) or a `llama-server` instance of the quantised local models with the
prompt cache disabled (`--no-cache-prompt --cache-ram 0`, see the `server_environment` block of the configs).
The local models are deterministic only for a fixed GPU layer placement; `audits/determinism*` document the
passes that were run.

### Paths inside the scripts

The scripts, configs, manifests and logs were produced in place on the project server and contain absolute
paths. Before release, the server's project directory was replaced everywhere by the literal placeholder
`<SERVER_ROOT>`, its parent directory by `<SERVER_PARENT>` and the account's home directory by `/home/<user>`;
no other content was changed. The server roots under `<SERVER_ROOT>/` map to this repository as follows:

| Server root | Repository path |
|---|---|
| `benchmark_1212_v1/` | `benchmark/` |
| `common_solved_kit_bench95/` | `ablation/common95/kit/` |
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
| `heuristics_bench95_v1/` | `optimization/common95/` |
| `heuristics_permodel_bench_v1/` | `optimization/per_model/` |
| `empirical_bench95_v1/` | `empirical_validation/common95/` |
| `empirical_bench_<famN>_v1/` | `empirical_validation/per_model/<famN>/` |
| `longcodezip_v1/` | `longcodezip/library_patches/` |
| `longcodezip_bench95_v1/` | `longcodezip/common95/` |

To run a script in place, replace `<SERVER_ROOT>` by a directory that contains the server-named roots (for
example a directory of symbolic links to the repository paths above), e.g.
`sed -i 's#<SERVER_ROOT>#/data/Code_Context_Reduction#g' script.py`.

## Licence and attribution

The programs in `benchmark/tasks/` are derived from Project CodeNet (IBM, CDLA-Permissive-2.0); the problem
statements are those of the AIZU Online Judge as distributed with CodeNet. Model completions are released
under the terms of the respective providers. The code and data of this package are released under CC BY 4.0
(see `LICENSE`).

## Citation

See `CITATION.cff`.
