# Excluded artifacts

Everything intentionally left out of this package, and why. Nothing listed here
was deleted from the study's own directories; this package was built entirely
by copying.

## 1. Raw model outputs

| Artifact | Status | Reason |
|---|---|---|
| Raw Qwen3-Coder-Next Q8_0 completions | **Included** | The model package carries an Apache-2.0 licence, reproduced in `model_outputs/redistribution_evidence/`. Model ran locally. |
| Raw Claude Sonnet 4.6 completions | **Excluded — permission unclear** | Anthropic API output. No provider term establishing redistribution rights is documented in this study's artifacts; permission was not inferred. |
| Raw GPT-5.4-mini completions | **Excluded — permission unclear** | OpenAI API output. Same reasoning. |
| Raw GLM-4.5-Air Q5_K_M completions | **Excluded — permission unclear** | Served locally, but the community quantisation `MichelRosselli/GLM-4.5-Air:Q5_K_M` returns no licence text when queried, so none could be documented. |
| Reconstructed program / fragment files (`solution_*.py`, `fragment_*.pyfrag`) for Claude, GPT, GLM | Excluded | These are verbatim model output re-indented; they fall under the same decision as the raw completions. Released for Qwen. |
| Per-task evaluation records, all four models | **Included** | Measurements, not model responses. Where a record embeds the short extracted fragment that was executed and scored, it is retained, because the verdict is not reproducible without it. |
| Generation metadata (parameters, token usage, timings, prompt hashes), all four models | **Included** | Contains no model-generated text. |

Scope of the exclusion, concretely: for Claude, GPT and GLM this package omits
`raw_completion.txt`, the raw generation index files and the standalone
extracted `solution_*.py` / `fragment_*.pyfrag` files. It retains their
`generation_metadata.json`, their offline screening summaries and reports, and
their per-task evaluation records.

## 2. Credentials and secrets

| Artifact | Status | Reason |
|---|---|---|
| `dataset/configs/secrets/claude.env`, `gpt.env`, `glm.env` | Excluded | Credential files. Never copied into this package and never opened while it was built. |
| API keys of any kind | Excluded | Security. The released config files record only the *name* of the environment variable to read and state `"key_value_in_this_file": false`. |
| SSH keys, cloud credentials, private account data | Excluded | None were present in the artifact tree; none are included. |

A pattern scan over every text file in this package found **zero** credential
values. The only matches were environment-variable *names*
(`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`) in configs, logs and a README, and the
word `token=` inside a benchmark program that implements a tokenizer.

## 3. Model weights and caches

| Artifact | Status | Reason |
|---|---|---|
| Qwen3-Coder-Next Q8_0 weights (~84 GB) | Excluded | Obtain from the provider. |
| GLM-4.5-Air Q5_K_M weights (~83 GB) | Excluded | Obtain from the provider. |
| Ollama model blobs and manifests | Excluded | Model cache. |
| Tokenizer download caches | Excluded | Reconstructible; identities and revisions are pinned in `token_measurement/configs/`. |

## 4. Upstream corpus

| Artifact | Status | Reason |
|---|---|---|
| Project CodeNet raw Python corpus (~3.3 M files) | Excluded | Upstream dataset, not ours to redistribute. Obtain from IBM. |
| `stage01_raw_scan.jsonl` (2.2 GB), `stage01_ast_valid.jsonl` (2.1 GB) | Excluded | Whole-corpus scan manifests. Not needed for any reported number beyond the funnel counts, which are in `benchmark/construction/reports/`. |
| `stage02_loc_filtered.jsonl` (22 MB), `stage04_all11_original.jsonl` (19 MB), `stage04_category_audit_all.jsonl` (32 MB), `stage05_mask_candidates.jsonl` (20 MB), `stage07_masked_valid.jsonl` (125 MB) | Excluded | Intermediate whole-corpus manifests upstream of the released tasks. The funnel counts and category distributions they support are reported in `benchmark/construction/reports/`. The manifests from primary-source selection onward *are* included, in `benchmark/manifests/`. |
| `dataset/data/source_cache/stage04_sources.jsonl` (139 MB) | Excluded | Cache of upstream source text for the whole filtered corpus. |

## 5. Superseded and abandoned artifacts

| Artifact | Status | Reason |
|---|---|---|
| `stage02_loc_filtered_100_700_SUPERSEDED.jsonl` and its report and log | Excluded | Superseded LOC filter bound; not used by the final benchmark. |
| `stage09_test_candidates_pilot25{,_v2,_v3}.jsonl` and their reports | Excluded | Pilot runs superseded by the full stage-09 run, which is included. |
| `stage01_run1_nfs_hole.log` | Excluded | Log of an aborted first run. The incident itself is reported in `benchmark/audits/stage01_integrity_incident_report.txt`, which *is* included. |
| `v1` ownership / dataset-build / audit scripts | **Included** | Kept alongside the `v2` scripts the paper uses, because the ablation-construction section reports the difference between them. |
| Per-model extractor baseline results (`offline_outputs_modelspecific` per-task trees) | Partially excluded | The summary CSVs and screening reports are included, because one reported table compares the per-model extractor against the unified one. The per-task trees, being superseded by the unified evaluation, are not. |
| Draft LaTeX sections not included by the final `main.tex` — `atomic_and_pair_tables.tex`, `executed_pairs_results.tex`, `noisy_or_regression.tex`, `qwen_combination_error_calibration.tex`, `qwen_two_pair.tex`, `two_pair_error_calculation.tex`, `two_pair_regression.tex` | Excluded | Not part of the final paper. The experiments they describe are still released under `experiments/combinations/` and `experiments/calibration/`, because they are the provenance of the calibrated `beta = 0.61`. |
| `.pp_backup/` (earlier copies of the paper sections) | Excluded | Superseded drafts. |
| LaTeX build artifacts (`.aux`, `.log`, `.fls`, `.fdb_latexmk`), compiled paper PDFs | Excluded | Build products, not data. The `.tex` sources of every reported table are included. |
| `token_reduction/PaperA_MultiSWE_new/` | Excluded | Contains only a stale Node compile cache from an unrelated branch; no scientific content. |
| `old_dataset_198/`, `PaperA_CodeNet_Completion/`, `Trash/` | Excluded | Superseded 198-task study and scratch directories, not used by the final paper. |

## 6. Environment and machine artifacts

| Artifact | Status | Reason |
|---|---|---|
| `__pycache__/`, `*.pyc`, `.pytest_cache/` | Excluded | Python caches. |
| `venv/`, `.venv/`, `node_modules/` | Excluded | Environments. |
| `.git/` metadata | Excluded | Not part of the artifact. |
| `.DS_Store`, editor backups and swap files | Excluded | Machine noise. |
| `*.pid` files from generation runs | Excluded | Process ids of a run on one machine; no scientific content. |
| `tmp_exec/` sandbox scratch | Excluded | Empty transient execution directory. |

## 7. Artifacts promised but not found in a machine-readable form

| Artifact | Status | Detail |
|---|---|---|
| MILP result grids for the four per-model `(beta, constraint)` comparisons | **Not available as data** | The paper's `*_compare_with_milp.tex` files state that the MILP columns "were supplied as solver output and are transcribed here". The study did not write those grids to a CSV, and none exists anywhere in the artifact tree. The *implementations* are released — `optimization/milp/optimizers_v1.py` (`milp_tmeb`, `milp_emtt`) and `optimization/milp/benchmark_runtime.py`, which solves exactly these `5 x 5` grids for all four models with scipy/HiGHS — so the grids can be regenerated. The reported values remain available in `results/tables/latex/*_compare_with_milp.tex`. Nothing was fabricated to fill this gap. |
| Exact-vs-heuristic CSV for models other than Qwen | Not produced | `optimization/exhaustive_validation/qwen_{tmeb,emtt}_exact_vs_heuristic.csv` covers the Qwen surrogate study. The equivalent comparison for Claude, GPT and GLM exists only as the reported LaTeX tables, for the reason above. |
| Standalone plotting script for the seven EMTT figures and the three budget-sweep figures | Not separate | Those figures are produced inside `stage567_emtt.py` and `stage567_sweep.py` rather than by a dedicated `stage7_plot.py`. The scripts are released under `scripts/empirical_validation/`; only the five TMEB budget plots have a separate `stage7_plot.py`, which is under `scripts/plotting/`. |

## 8. Portability limitations

| Item | Status | Detail |
|---|---|---|
| Absolute paths `/ourdisk/hpc/synergy/research6302/...` in ~5,400 released files | Retained | Present in historical evaluation records, audit JSON, generation metadata and logs. Not rewritten: these files are the scientific record and editing them would be a modification. All newly written documentation in this package uses relative paths. |
| Compute hostname `oneai` / `oneai.ourcloud.ou.edu` in some audit JSON and the environment report | Retained | Identifies the machine the study ran on; part of the execution record. |
| Local home paths in `environment_report.txt`, `pipeline_config.json`, the Ollama server log | Retained | Historical environment capture. |
| Email address inside benchmark program `task_000302` | Retained | A comment written by the original author of an upstream Project CodeNet submission. Removing it would change the program bytes and invalidate the SHA-256 chain across manifests, ownership spans, ablation datasets, prompts and audits. Flagged here so the decision is visible before publication. |
| Colons in some released filenames (`solution_fence:first_indent_level_to_mask_indent.py`) | Retained | The extraction-candidate name is part of the filename and appears in the evaluation records that reference it. Colons are legal on Linux and macOS but not on Windows; extract this package on a POSIX filesystem, or rename on extraction, if Windows support is needed. |
