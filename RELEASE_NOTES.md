# Release notes

**Package:** `DrZane_Paper_A_artifact_release`
**Assembled:** 2026-09-05
**Scope:** the final released artifacts of Paper A, copied unmodified from the
study's working directories.

---

## 1. What this release is

This package supports the paper's Data Availability statement. It contains the
454-task FIM benchmark with its construction and audit artifacts; the
category-ownership maps and the eleven atomic ablations; the generation,
evaluation and token-measurement scripts; the TMEB and EMTT heuristic and MILP
implementations; and the data underlying the reported tables, figures,
optimisation results and empirical evaluations.

Nothing was re-run, re-fitted or recomputed while this package was assembled.
No model was called. No result value was edited. Every file is a byte-for-byte
copy of the artifact the study produced, except where this document says
otherwise.

## 2. Source benchmark provenance

Every Python program in the benchmark originates from **Project CodeNet**
(IBM). The construction pipeline scanned the CodeNet Python corpus, filtered by
lines of code, selected one primary submission per problem, detected the eleven
context categories, enumerated and selected a single mask region per program,
validated execution in a sandbox, generated and validated five test cases per
task, regenerated expected outputs, attached problem descriptions and audited
those descriptions for leakage of the masked region.

Consequences for this release:

* The programs are redistributed **verbatim**, including comments their
  original authors wrote. One task (`task_000302`) contains an email address
  inside such a comment, present in the upstream CodeNet submission. It is
  retained because the benchmark's SHA-256 chain — manifests, ownership spans,
  ablation datasets, prompts and audits — is computed over the exact bytes, and
  editing the program would invalidate every downstream artifact. Anyone
  publishing this repository should be aware of it.
* This package **does not relicense** upstream content. Project CodeNet's own
  licence and terms govern the programs and problem descriptions.
* The raw CodeNet corpus itself is **not** redistributed here — only the 454
  selected, masked and tested programs.

## 3. Upstream dependencies

| Dependency | Role | Included? |
|---|---|---|
| Project CodeNet (IBM) | source corpus for every task | No — obtain from IBM |
| Qwen3-Coder-Next Q8_0 (Ollama, local) | baseline / ablation / all Qwen experiments | Weights: no. Licence text: yes |
| GLM-4.5-Air Q5_K_M (Ollama, local) | baseline / ablation | Weights: no |
| Claude Sonnet 4.6 (Anthropic API) | baseline / ablation / empirical validation | API service |
| GPT-5.4-mini (OpenAI API) | baseline / ablation / empirical validation | API service |
| `transformers`, `tiktoken` tokenizers | token measurement | No — pinned revisions in `token_measurement/configs/` |
| `scipy.optimize.milp` (HiGHS) | exact MILP and runtime benchmark | No — a normal pip dependency |

Users remain responsible for the applicable upstream dataset licences and
model-provider terms of service.

## 4. Package scope

Included in full:

* The 454-task benchmark and the 56-task common-solved subset, all six files
  per task.
* Benchmark construction scripts, per-stage reports, construction logs, the
  filtering and construction manifests behind the released tasks, and the
  reconstruction, coverage, execution-safety, leakage and final audits.
* The eleven-category ownership specification, frozen ownership maps,
  provenance and carve-out records, the eleven atomic ablation datasets and
  their manifests, and the mutual-exclusivity, transformation-isolation,
  prompt-integrity and source-integrity audits.
* Per-model configuration files for every execution phase.
* Baseline: prompts, preflight, generation metadata for all 454 tasks and all
  four models, and per-task evaluation records under the unified extractor.
* Atomic ablation: generation metadata and indices, per-category evaluation
  records and summaries, result tables, failure modes, integrity audits.
* Token measurement: baseline, corrected baseline, per-category counts,
  tokenizer identities and revisions, scripts and aggregates.
* Calibration: atomic metrics, beta observations, the fitted surrogate with
  diagnostics and frozen parameters, the enumerated subset space, the Pareto
  frontier.
* Combination experiments: calibration batch, random 20-pair sample, 35-pair
  regression, matched pairs, held-out validation, optimiser-selected
  verification — datasets, manifests, proposals and per-subset evaluation
  records.
* Optimisation: both greedy heuristics, both MILP formulations, exhaustive
  enumeration, optimiser self-tests, instance data, selection matrices, result
  grids and runtime measurements.
* Empirical validation: forty heuristic selections across four models, and the
  Qwen TMEB budget and EMTT target sweeps, with datasets, evaluation records,
  token counts and analysis outputs.
* All fifteen figures and all reported tables.

## 5. Raw-output redistribution decisions

Decided per model, from documentation available in the study's artifacts. No
permission was inferred.

| Model | Decision | Reasoning |
|---|---|---|
| **Qwen3-Coder-Next Q8_0** | **INCLUDED** | The model package itself carries an Apache License 2.0 block, reproduced verbatim in `model_outputs/redistribution_evidence/qwen3-coder-next_q8_0_LICENSE.txt`. The model ran locally on the study's own hardware. This is documented permission, not inference. |
| **Claude Sonnet 4.6** | **EXCLUDED — permission unclear** | Completions were produced through the Anthropic API. No provider term establishing a right to redistribute them is documented in this study's artifacts, so no such right is asserted. |
| **GPT-5.4-mini** | **EXCLUDED — permission unclear** | Completions were produced through the OpenAI API. Same reasoning. |
| **GLM-4.5-Air Q5_K_M** | **EXCLUDED — permission unclear** | Served locally, but the community-redistributed quantisation used (`MichelRosselli/GLM-4.5-Air:Q5_K_M`) returns no licence when queried, so no licence could be documented for it. |

**Per-task evaluation records are released for all four models.** They are
measurements: task identity, winning extraction candidate, syntax validity,
per-test pass/fail, failure classification, timings and the SHA-256 of the
prompt. Some record formats (`results.jsonl`, `ablation_results_long.*`) embed
the *short extracted fragment* that was executed and scored — typically one to
three lines filling the masked region. That fragment is retained for all four
models, because a pass/fail verdict on an unshown fragment is not a
reproducible measurement. Complete verbatim responses, and the standalone
reconstructed program files, are released for Qwen only.

## 6. Known limitations

* **Absolute paths.** Historical records — evaluation records, audit JSON,
  generation metadata, logs — contain the absolute paths of the machine the
  study ran on (`/ourdisk/hpc/synergy/research6302/...`) and its hostname.
  These were deliberately not rewritten: the paths are part of the provenance
  chain and editing scientific result files to tidy them would be a
  modification of the record. Newly written documentation in this package uses
  relative paths throughout. Scripts you re-run will need their root pointed at
  your checkout.
* **MILP grids for the four models.** The MILP columns of the per-model
  comparison tables were transcribed from solver output into the LaTeX source;
  the study never wrote them to a CSV. The formulations are released and
  regenerate them.
* **Determinism.** Qwen and GLM ran locally at `temperature 0`, `top_k 1`,
  `seed 42`. GPT-5.4-mini accepted `seed 42` as a best-effort hint only.
  Claude Sonnet 4.6 exposes no seed at all. Regenerating completions will not
  necessarily reproduce the stored ones.
* **Benchmark construction from scratch** requires the full Project CodeNet
  Python corpus, which is not redistributed here. Stages from mask selection
  onward re-run against the released manifests.
* **Superseded artifacts.** Where the study produced more than one version of
  an artifact, only the version the paper uses is released, except where an
  earlier version is needed to reproduce a reported comparison — the per-model
  extractor summaries are kept for exactly that reason.

## 7. Licensing

No new licence is asserted over upstream content. Project CodeNet material
remains under its own terms; the Qwen model package's Apache-2.0 licence is
reproduced as evidence for the raw-output decision and is not a licence grant
over this repository. The scripts and analysis code written for this study are
released with the paper; if a licence is required for them it should be added
at publication time.

## 8. Verifying this release

```
shasum -a 256 -c CHECKSUMS.sha256      # macOS
sha256sum -c CHECKSUMS.sha256          # Linux
```

`MANIFEST.csv` lists every file with its size, SHA-256 and artifact group.

## 9. What is not here

See `exclusions/EXCLUDED_ARTIFACTS.md`.
