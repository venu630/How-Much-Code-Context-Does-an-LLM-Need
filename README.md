# Context Ablation for Fill-in-the-Middle Code Completion — Reproducibility Package

This repository is the public artifact package for **Paper A**. It contains the
454-task fill-in-the-middle (FIM) Python benchmark built for the study, the
category-ownership specification and the eleven atomic context ablations, the
four-model baseline and ablation executions, the token measurements, the two
optimisation problems (TMEB and EMTT) with their heuristic, MILP and
exhaustive implementations, and the data behind every table and figure in the
paper.

Everything here is *released* material only. Nothing in this package was
re-run, re-fitted or recomputed while it was assembled; every number is the
number the paper reports.

---

## Overview

The study asks a single question in two directions:

* **How much accuracy does a model lose when a specific kind of context is
  removed from a code-completion prompt, and how many tokens does that save?**
* **Given those per-category measurements, which set of context categories
  should be removed?**

To answer the first question, 454 FIM tasks are built from Project CodeNet
Python submissions; four models are run on all of them; the 56 tasks that all
four models solve perfectly form a common-solved subset; and eleven mutually
exclusive context categories are ablated one at a time on that subset
(11 x 4 models x 56 tasks = 2,464 executed instances, 616 variants per model).

To answer the second, the per-category error `e_i` and token saving `t_i` are
fed into two constrained selection problems under an anchored error model
`E_beta(S) = (1-beta)*max_i e_i + beta*sum_i e_i`:

* **TMEB** — Token Maximisation under an Error Budget.
* **EMTT** — Error Minimisation under a Token Target.

Both are solved with greedy heuristics, with an exact MILP, and by exhaustive
enumeration; the selections the heuristics return are then *executed* against
the real models to check that the predicted error and token reduction hold.

---

## Repository contents

| Path | Contents |
|---|---|
| `benchmark/` | The 454-task FIM benchmark, the 56-task common-solved subset, construction scripts' outputs, filtering manifests, construction logs and reconstruction/coverage/leakage audits. |
| `category_ablation/` | The eleven-category ownership specification, frozen ownership maps, carve-out rules, the eleven atomic ablation datasets, their manifests and the mutual-exclusivity / isolation / source-integrity audits. |
| `experiments/` | Baseline (454 tasks x 4 models), atomic ablation (11 x 4 x 56), calibration of the `beta` error model, combination experiments, and empirical validation of the optimiser-selected subsets. |
| `optimization/` | TMEB and EMTT: greedy heuristics, MILP formulations, exhaustive/brute-force ground truth, optimiser self-tests, inputs and result tables. |
| `token_measurement/` | Baseline and per-category token counts, tokenizer identities and revisions, counting scripts and aggregate summaries. |
| `scripts/` | One canonical copy of every script used by the study, grouped by stage. |
| `configs/` | Per-model configuration files (baseline, ablation, empirical validation) recording model identity, decoding parameters and client library versions. |
| `results/` | The final tables (LaTeX), the final figures (PDF/PNG), narrative summaries, and a machine-readable index mapping each paper table and figure to its data and its generating script. |
| `model_outputs/` | Per-task evaluation records, and raw model completions for the model whose licence permits redistribution. |
| `reproduction/` | `REPRODUCE.md`, `PIPELINE.md` and environment notes. |
| `exclusions/` | `EXCLUDED_ARTIFACTS.md` — everything intentionally omitted, and why. |
| `MANIFEST.csv` | Every file in the package with its size, SHA-256 and artifact group. |
| `CHECKSUMS.sha256` | SHA-256 of every file, verifiable after download and extraction. |

---

## Benchmark

`benchmark/final_454/` holds the released benchmark: **454 fill-in-the-middle
tasks**, each in its own directory `tasks/task_NNNNNN/` containing

| File | Contents |
|---|---|
| `original.py` | The complete, unmodified source program. |
| `masked.py` | The same program with one contiguous region replaced by the mask marker. The model sees this. |
| `ground_truth.py` | The exact text that was removed — the reference completion. |
| `tests.json` | **Five** input/expected-output test cases for the task. |
| `description.json` | The natural-language problem description shown in the prompt. |
| `metadata.json` | Task provenance: source problem and submission ids, the masked AST node type, the mask position bin, and the character span of the masked region. |

A task is scored **correct only when all five tests pass**. `manifest.jsonl`
carries one record per task, and `pipeline_config.json` records the parameters
the construction pipeline ran under.

Supporting artifacts:

* `benchmark/construction/scripts` → see `scripts/benchmark/pipeline/` (stages 00–16).
* `benchmark/construction/reports/` — per-stage construction reports (funnel counts, category detection, mask candidate enumeration and selection, test generation).
* `benchmark/construction/logs/` — the console logs of each pipeline stage.
* `benchmark/manifests/` — the filtering and construction manifests behind the released tasks (primary-source selection, mask selection, test candidates, coverage, final tests, regenerated outputs, descriptions and the description audit).
* `benchmark/audits/` — the reconstruction, mask-coverage, execution-safety, description-leakage and final verification audits, including `stage16_final_audit.json`.

## Experimental subset

`benchmark/common_solved_56/` holds the **56-task common-solved subset**: the
tasks on which *all four* baseline models scored 5/5 on the full 454-task run.
Because every model starts from 56/56 on this subset, an ablation's effect is
read directly as an accuracy drop, with no baseline differences to subtract.
All ablation, combination and optimisation experiments use this subset.

`provenance.json` records how the subset was derived from the 454-task
benchmark, and `README.md` describes the accompanying kit (prompts, per-model
configs, token counting).

## Context categories

The eleven mutually exclusive context categories, in the numbering used
throughout the package:

| # | Category | Ablation dataset |
|---|---|---|
| 01 | Import statements | `01_no_import_statements` |
| 02 | Global declarations | `02_no_global_declarations` |
| 03 | Function and class signatures | `03_no_function_class_signatures` |
| 04 | Conditional headers | `04_no_conditional_headers` |
| 05 | Loop headers | `05_no_loop_headers` |
| 06 | I/O statements | `06_no_io_statements` |
| 07 | Return and control transfer | `07_no_return_control_transfer` |
| 08 | Assignment and expression operations | `08_no_assignment_expression_operations` |
| 09 | Comments | `09_no_comments` |
| 10 | Blank lines | `10_no_blank_lines` |
| 11 | Whitespace and formatting | `11_no_whitespace_formatting` |

Ownership is assigned character-span by character-span over each task's visible
source, so the categories partition the context and never overlap.
`category_ablation/ownership/` holds the frozen ownership map, the ownership
summary and the carve-out records produced by the precedence rules;
`category_ablation/audits/` holds the mutual-exclusivity, transformation
isolation, prompt-integrity and source-integrity audits.

## Experiments

**Baseline** (`experiments/baseline/`). All 454 tasks against four models:

| Model | Provider / serving |
|---|---|
| Qwen3-Coder-Next Q8_0 | local, Ollama |
| Claude Sonnet 4.6 | Anthropic API |
| GPT-5.4-mini | OpenAI API |
| GLM-4.5-Air Q5_K_M | local, Ollama |

Prompts, preflight report, generation metadata, and per-task evaluation
records under a single **unified extractor** used for all four models. The
superseded per-model extractor results are retained in summary form because
one reported table compares the two extraction procedures.

**Atomic ablation** (`experiments/atomic_ablation/`). 11 categories x 4 models
x 56 tasks. Generation metadata and indices, per-category evaluation records
and summaries, per-category and per-model result tables, failure-mode
breakdowns, and the generation- and evaluation-integrity audits.

**Token measurement** (`token_measurement/`). Baseline token counts over the 56
programs, the corrected baseline basis used by the optimisation sections, and
per-category ablated counts, for each of the four models' own tokenizers.
`token_measurement/configs/` pins the tokenizer identity and revision used per
model.

**Calibration and combination experiments** (`experiments/calibration/`,
`experiments/combinations/`). The atomic metrics table, the `beta` observations
and the fitted surrogate with its diagnostics and frozen parameters, the
enumerated subset space and Pareto frontier, and the executed combination
batches: calibration combinations, a random 20-pair sample, a 35-pair
regression set, matched pairs, a held-out validation set, and the empirical
verification of optimiser-selected subsets.

**TMEB, EMTT and MILP validation** (`optimization/`). The two greedy heuristics
(`optimization/heuristics/`), the MILP formulations and the runtime benchmark
(`optimization/milp/`), exhaustive enumeration with the optimiser self-tests
and the exact-versus-heuristic comparison (`optimization/exhaustive_validation/`),
and per-model instance data, selection matrices and result grids
(`optimization/results/`).

**Empirical evaluation** (`experiments/empirical_validation/`). The subsets the
heuristics select are actually executed: forty heuristic selections across the
four models, and the Qwen TMEB budget sweeps and EMTT token targets whose
measured error and token reduction are plotted against the formula prediction.

## Reproduction

See **[`reproduction/REPRODUCE.md`](reproduction/REPRODUCE.md)** for a
step-by-step sequence. Each step is marked either

* `NO MODEL EXECUTION REQUIRED` — reproducible from the released files alone, or
* `MODEL/API EXECUTION REQUIRED` — needs access to the model or provider.

The high-level flow is in [`reproduction/PIPELINE.md`](reproduction/PIPELINE.md).

## Model-output availability

Raw completions are released only where the provider's terms, as documented in
this package, permit redistribution.

| Model | Raw completions | Basis |
|---|---|---|
| Qwen3-Coder-Next Q8_0 | **INCLUDED** | Apache License 2.0, reproduced from the model package itself in `model_outputs/redistribution_evidence/`. Run locally. |
| Claude Sonnet 4.6 | **EXCLUDED — permission unclear** | Generated through the Anthropic API. No provider term establishing redistribution rights is documented in this study's artifacts. |
| GPT-5.4-mini | **EXCLUDED — permission unclear** | Generated through the OpenAI API. No provider term establishing redistribution rights is documented in this study's artifacts. |
| GLM-4.5-Air Q5_K_M | **EXCLUDED — permission unclear** | Served locally, but the community-redistributed quantisation carries no licence metadata in its package, so no licence could be documented. |

**Per-task evaluation records are included for all four models.** They carry
task identity, the extraction candidate that won, syntax validity, per-test
pass/fail, the failure classification and timing. Where a record embeds the
short extracted fragment that was executed and scored, that fragment is
retained, because the measurement is not interpretable without it; complete
verbatim responses are withheld for the three restricted models. The exact
scope of every exclusion is recorded in
[`exclusions/EXCLUDED_ARTIFACTS.md`](exclusions/EXCLUDED_ARTIFACTS.md).

## Provider and upstream dependencies

* **Project CodeNet** (IBM) is the upstream source of every Python program in
  the benchmark. Its licence and terms govern that content; this package does
  not relicense it. Programs are redistributed verbatim, including any comments
  their original authors wrote.
* **Model weights are not included.** Qwen3-Coder-Next and GLM-4.5-Air must be
  obtained from their providers; Claude Sonnet 4.6 and GPT-5.4-mini are API
  services.
* **API credentials are not included** and never were stored in any config in
  this package; the configs name only the environment variable to read.
* Users of this package remain responsible for complying with the applicable
  upstream dataset licences and model-provider terms of service when they
  re-run any part of the pipeline or redistribute anything derived from it.

## Integrity

Every file is listed in `MANIFEST.csv` with its SHA-256, and `CHECKSUMS.sha256`
allows the whole package to be verified after extraction:

```
shasum -a 256 -c CHECKSUMS.sha256      # macOS
sha256sum -c CHECKSUMS.sha256          # Linux
```

## Citation

See [`CITATION.cff`](CITATION.cff). Paper metadata is not final; the file uses
explicit placeholders where it is not yet known.
