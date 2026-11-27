# Release notes

## Provenance

The package was assembled on 2026-11-24/25 by copying files from the experiment roots on the project server
(`<SERVER_ROOT>/`); every copied file was checked against its source by size (320,995 files, 4.615 GB, no
mismatch). No experiment was re-run and no number was recomputed. Two edits were made after copying and are
described below (path placeholders and compression of seventeen large files); `MANIFEST.csv` lists every file
with its size and SHA-256 as released. The paper tables and figures in `paper_artifacts/` are the files the
manuscript includes.

## Redaction and compression

* **Path placeholders.** The absolute path of the project directory on the server was replaced by the literal
  string `<SERVER_ROOT>`, its parent directory (which holds a few earlier roots that some scripts and logs
  mention) by `<SERVER_PARENT>`, and the account's home directory by `/home/<user>`, in the 105,323 text files
  that contained them (prompt manifests, strategy validation records, configs, logs, scripts, per-unit result
  records). Nothing else in those files was changed, and the file modification times were preserved. See README,
  "Paths inside the scripts". The API keys of the hosted models were read from files under
  `<SERVER_PARENT>/dataset/configs/secrets/`; the configs name that path and no key value appears anywhere
  in the package.
* **Compression.** Seventeen files larger than 40 MB were gzip-compressed (`.gz`); the list is in README,
  "Compressed files". Their checksums in `CHECKSUMS.sha256` are those of the compressed files.
* **Secret scan.** The tree was scanned for API keys, tokens, private keys, credentials files, e-mail addresses
  and host names before publication; none of the project's credentials or host names are present. One upstream
  CodeNet submission (problem p03175, `benchmark/tasks/task_000727_p03175/` and its mutants and judge records)
  carries its original author's e-mail address in a source comment; it is part of the public CodeNet dataset and
  was left unchanged so that the benchmark programs stay byte-identical to the originals.
* **Build caches and backups.** A `.hypothesis/` example cache and a `.bak_run0/` backup folder under `benchmark/` were dropped.

## What was intentionally left out

| Omitted | Why |
|---|---|
| Per-unit evaluation directories (`evaluation/<family>/<set>/<task>/offline_screening_result.json`, the spliced solution programs and fragments) | About 100 kB per unit, 70,000+ units. Every field of these files is also in the per-unit record of `results.jsonl` / `ablation_results_long.jsonl` (extracted completion, per-input outcomes, failure classification); the spliced program is reproduced by the kit's extractor from `raw_completion.txt` and `masked.py`. |
| Per-task directories of the regenerated-baseline screening in `ablation/common95/kit_repetitions/experiments/` | Same reason; the per-run `*_offline_screening_results.jsonl` and `summary.csv` are kept. |
| Virtual environments (`venv_prog`, `venv_tr`, `venv_highs`, the laptop kit environment) | Rebuilt from the versions in README (Python 3.12.3, numpy 2.5.4, scipy 1.18.1, numba 0.68.1, networkx 3.7, sortedcontainers; highspy for the MILP; anthropic 0.115.0, openai 2.43.0 for the API clients). |
| Model weights, the Ollama blobs, the Hugging Face cache (Qwen2.5-Coder-7B-Instruct scorer, tokenizers) | Downloadable from the providers; identities and digests are in the configs. |
| The LongCodeZip clone | Public at https://github.com/YerbaPage/LongCodeZip (commit 617a30b4); the patches applied to it are in `longcodezip/library_patches/`. |
| `benchmark/logs/tar_members.txt` (664 MB listing of the CodeNet archive members) | Size; it is a plain listing of the upstream archive. |
| Pilot and superseded runs of the benchmark (`*_pilot10_run0`, `inputs_superseded_venvtr_run0`, `strategies_superseded_run0`, `mutation_run_c_loaded`, the Devstral trial) | Not used by the paper. Their summaries are in `benchmark/pilot/`. |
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

## Model identities

| Family | Model identifier in the configs |
|---|---|
| qwen | `qwen3-coder-next:q8_0` (llama-server from Ollama 0.34.4, model blob sha256 in the config) |
| glm | `MichelRosselli/GLM-4.5-Air:Q5_K_M` (same server) |
| claude | `claude-sonnet-4-6` (Anthropic API) |
| gpt | `gpt-5.4-mini` (OpenAI API) |
