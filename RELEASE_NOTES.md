# Release notes

## Reorganisation of 2026-11-30

The repository was rearranged so that the dataset is easy to find; no result file was changed.

* `benchmark/` became `dataset_pipeline/`. The models' completions and verdicts on the pool (`generation/`, `judge/`,
  `configs/`, `audits/`, `results/judge_*.jsonl`, the generation and judging logs) moved to `baseline_results/`, with a
  copy of `final588_tables.{md,json}`. `benchmark/README.txt` is now `dataset_pipeline/pool_1212_export_note.txt`.
* `dataset_pipeline/corpus_filtering_and_masking/` is new: scripts 00 to 07 of the filtering and masking stages, their
  stage reports and `pipeline_config.json`, copied from the server with the same path placeholders as the rest of the
  package (the name of the server's project disk was replaced by "the project disk").
* `final_dataset/` is new: the 588 accepted problems, copied from `dataset_pipeline/` by
  `dataset_pipeline/scripts/assemble_final_dataset.py`, which was written for the release and verifies every copy.
* `ablation/common95/kit/` became `common_dataset/`.
* `README.md` was rewritten to follow the sections, tables and figures of the paper. The notes below and many file
  names, logs and scripts number sections as in the long-form report; README, "Paper item to file", gives the mapping.
* `paper_values/` is new: Table 4 with whole-number counts (Claude and GPT: the ten-run mean rounded half up) and the
  common-solved-set selections and validation recomputed with those error rates from the stored runs, written by
  `paper_values/build_paper_values.py`. No model was called and no stored record was edited.
* `CITATION.cff` now names the authors. `MANIFEST.csv` and `CHECKSUMS.sha256` were rebuilt.

## Provenance

The package was assembled on 2026-11-24/25 by copying files from the experiment roots on the project server
(`<SERVER_ROOT>/`); every copied file was checked against its source by size (320,995 files, 4.615 GB, no
mismatch). No experiment was re-run and no number was recomputed. Two edits were made after copying and are
described below (path placeholders and compression of seventeen large files); `MANIFEST.csv` lists every file
with its size and SHA-256 as released. The paper tables and figures in `paper_artifacts/` are the files the
manuscript includes.

**Update of 2026-11-29.** Three further experiment roots were copied from the server under the same rules
(size-checked against their sources, nothing re-run, nothing recomputed): the LongCodeZip comparison at the 71 pp
budget across β (`longcodezip/beta71/`, Section 10), the coverage study of the 526 never-executing masked regions
(`dead_regions/`, Section 11) and the per-unit timeout accounting of both empirical studies (`timeouts/overview/`,
Section 12). The timeout bounds of Section 8 (`timeouts/e16/`), the EMTT β selection of Section 9
(`beta_selection/`) and the appendix runtime table (`optimization/runtime/`) were computed from stored records on a
laptop copy and are included with their scripts. The paper tables and figures in `paper_artifacts/` were replaced by
the current versions and the generators of the new sections added. `MANIFEST.csv` and `CHECKSUMS.sha256` were rebuilt.
A second update on 2026-11-30 added the held-out validation (`heldout/`, Section 13) under the same rules; its evaluation was interrupted by a storage outage and a server reboot on 2026-11-30 and resumed from the per-unit caches (nothing regenerated; the chain logs record the interruption), and the restore step of its post-processing script had to be rerun by a follow-up script because of a shell-variable bug (`heldout/scripts/run_heldout_post_fix.sh`, logged in every root's `logs/chain_post.log`).

## Single-strategy convention

The paper reports one value for each single-category strategy everywhere: the value of the Section 2 ablation table
(run 1 for qwen, run 2 for glm, the ten-run mean for claude and gpt on the common set; run 1 on the per-model sets). A
single-category set selected in Sections 3 to 6 is byte-identical to the corresponding ablation variant, yet its
re-execution in Section 5 gave a different value for the local models (the llama-server is deterministic only for a
fixed GPU layer placement) and, on the per-model sets, because of unresolved timeouts. The release therefore keeps
both: `empirical_validation/*/results/` holds the files as the paper uses them (`empirical_validation/scripts/
canonize_singletons.py` rewrote the single-category rows to the ablation values, recomputed the flags and summaries
and added a `Source` column, "ablation run" or "re-executed"), and `empirical_validation/*/results_asrun/` holds the
same files with every set at its re-executed value. `longcodezip/common95/selection/matched_rates_tmeb_bench95.csv`
follows the same convention, with `matched_rates_tmeb_bench95_asrun.csv` beside it. The per-unit records in
`evaluation/` and the token counts are untouched (tokens do not depend on the run).

## Redaction and compression

* **Path placeholders.** The absolute path of the project directory on the server was replaced by the literal
  string `<SERVER_ROOT>`, its parent directory (which holds a few earlier roots that some scripts and logs
  mention) by `<SERVER_PARENT>`, and the account's home directory by `/home/<user>`, in the 105,323 text files
  that contained them (prompt manifests, strategy validation records, configs, logs, scripts, per-unit result
  records). Nothing else in those files was changed, and the file modification times were preserved. See README,
  "Paths inside the scripts". The API keys of the hosted models were read from files under
  `<SERVER_PARENT>/dataset/configs/secrets/`; the configs name that path and no key value appears anywhere
  in the package. In the update of 2026-11-29 the laptop home directory that a few generator scripts name was
  replaced by `/Users/<user>`.
* **Compression.** Seventeen files larger than 40 MB were gzip-compressed (`.gz`); the list is in README,
  "Compressed files". Their checksums in `CHECKSUMS.sha256` are those of the compressed files.
* **Secret scan.** The tree was scanned for API keys, tokens, private keys, credentials files, e-mail addresses
  and host names before publication; none of the project's credentials or host names are present. One upstream
  CodeNet submission (problem p03175, `dataset_pipeline/tasks/task_000727_p03175/` and its mutants, judge records and `final_dataset` copy)
  carries its original author's e-mail address in a source comment; it is part of the public CodeNet dataset and
  was left unchanged so that the benchmark programs stay byte-identical to the originals.
* **Build caches and backups.** A `.hypothesis/` example cache and a `.bak_run0/` backup folder under `benchmark/` (now `dataset_pipeline/`) were dropped; in the update of 2026-11-29 the `.hypothesis/` cache under `dead_regions/` and the per-unit evaluation directories of `longcodezip/beta71/` (same reason as below) likewise.

## What was intentionally left out

| Omitted | Why |
|---|---|
| Per-unit evaluation directories (`evaluation/<family>/<set>/<task>/offline_screening_result.json`, the spliced solution programs and fragments) | About 100 kB per unit, 70,000+ units. Every field of these files is also in the per-unit record of `results.jsonl` / `ablation_results_long.jsonl` (extracted completion, per-input outcomes, failure classification); the spliced program is reproduced by the kit's extractor from `raw_completion.txt` and `masked.py`. |
| Per-task directories of the regenerated-baseline screening in `ablation/common95/kit_repetitions/experiments/` | Same reason; the per-run `*_offline_screening_results.jsonl` and `summary.csv` are kept. |
| Virtual environments (`venv_prog`, `venv_tr`, `venv_highs`, the laptop kit environment) | Rebuilt from the versions in README (Python 3.12.3, numpy 2.5.4, scipy 1.18.1, numba 0.68.1, networkx 3.7, sortedcontainers; highspy for the MILP; anthropic 0.115.0, openai 2.43.0 for the API clients). |
| Model weights, the Ollama blobs, the Hugging Face cache (Qwen2.5-Coder-7B-Instruct scorer, tokenizers) | Downloadable from the providers; identities and digests are in the configs. |
| The LongCodeZip clone | Public at https://github.com/YerbaPage/LongCodeZip (commit 617a30b4); the patches applied to it are in `longcodezip/library_patches/`. |
| `dataset_pipeline/logs/tar_members.txt` (664 MB listing of the CodeNet archive members) | Size; it is a plain listing of the upstream archive. |
| Pilot and superseded runs of the benchmark (`*_pilot10_run0`, `inputs_superseded_venvtr_run0`, `strategies_superseded_run0`, `mutation_run_c_loaded`, the Devstral trial) | Not used by the paper. Their summaries are in `dataset_pipeline/pilot/`. |
| Superseded optimisation grids (`results_grid1_old`, `milp_grid1_old`, `budget_selection_5tier_old`) | Replaced by the final grids reported in the paper. |
| Backup copies (`*.bak*`, `*_before_*`) and shard files of the judge results | Working copies; the rebuilt `results/judge_<family>.jsonl` are the released ones. |
| `__pycache__`, `*.pyc`, `*.pid` | Build artefacts. |

## Known residue documented in the paper

* Empirical validation, per-model sets: 951 units keep a partial-timeout verdict after the pass-1 recheck
  (`empirical_validation/per_model/<famN>/logs/recheck_pass1.txt`); the empirical errors of Section 5.2 are upper bounds.
* Empirical validation, common set: the serial recheck was stopped after 50 of 142 units; the 92 unreached units
  keep the timeout verdict (`empirical_validation/common95/logs/`).
* LongCodeZip: three of the 24 targets (GPT 5 pp, GPT 7 pp, GLM 5 pp) lie below what the library delivers at
  rate 1.0 and use that setting; the Claude 71 pp pair reached 58.5 % reduction against the 64.7 % target after
  six trials (`longcodezip/common95/selection/calibrated_rates_<family>.csv`).
* The local models are deterministic only for a fixed GPU layer placement; the audits record the placement
  and the determinism passes of every study.
* LongCodeZip at 71 pp across β (Section 10): the second timeout recheck pass was stopped after 15 of 28 units
  (`longcodezip/beta71/logs/chain_post.log`); the remaining 13 keep the pass-1 verdict. The β = 0 targets of qwen,
  claude and gpt (80 to 85 % reduction) were approached but not reached within eight calibration trials
  (`longcodezip/beta71/selection/`).
* Dead regions (Section 11): four regions (p02591, p03314, p03513, p03934) are inside numba-compiled functions and do
  execute when the JIT is disabled; the coverage tracer cannot see them. They were not added back to the benchmark.

## Model identities

| Family | Model identifier in the configs |
|---|---|
| qwen | `qwen3-coder-next:q8_0` (llama-server from Ollama 0.34.4, model blob sha256 in the config) |
| glm | `MichelRosselli/GLM-4.5-Air:Q5_K_M` (same server) |
| claude | `claude-sonnet-4-6` (Anthropic API) |
| gpt | `gpt-5.4-mini` (OpenAI API) |
