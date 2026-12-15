# Dataset pipeline (Section 4.1, Figure 2)

How the 588-problem FIM benchmark was built from Project CodeNet. The finished benchmark is in
`final_dataset/`; this folder keeps every intermediate stage, including the 624 pool programs that were not
accepted.

## Phase 1 and 2: corpus filtering and mask construction

`corpus_filtering_and_masking/` holds the scripts, the configuration and one report per stage.

| Script | Stage | Programs left |
|---|---|---|
| `01_scan_raw_python.py` | Scan the CodeNet archive, parse with CPython 3.12 | 3,286,314 files, 3,160,467 parse |
| `02_filter_loc.py` | Keep 100 to 500 physical lines | 31,602 |
| `04_categories_original.py` | Require all eleven strategies in the program | 20,049 |
| `05_enumerate_mask_candidates.py` | Complete `If`, `For` or `While` nodes of 10 to 20 lines; all eleven strategies still visible after masking | 13,272, then 13,041 |
| `06_select_one_mask.py` | One mask per program, balanced over mask type and position | 13,041 |
| `07_build_masked_tasks.py` | Write `original.py`, `masked.py`, `ground_truth.py`; exact reconstruction; re-check the eleven strategies | 13,041 |
| `03_select_one_source_per_problem.py` | One program per CodeNet problem (run last) | 1,212 |

The archive itself and the large per-file manifests of these stages (several GB) are not included; the reports
carry the counts and distributions.

## Phase 3: covering inputs

Scripts in `scripts/`, outputs in the folders named in the table.

| Script | Output |
|---|---|
| `extract_statements_1212.py`, `translate_statements_opus.py` | `statements/` |
| `export_tasks_1212.py`, `build_prompts_1212.py` | `tasks/`, `manifest.jsonl`, `prompts_manifest.jsonl` |
| `extract_seeds_1212.py` | `seeds/` |
| `write_strategies_opus.py`, `validate_strategy.py` | `strategies/<pid>/` |
| `gen_inputs_1212.py` | `inputs/<pid>/` |
| `mutation_score_1212.py` | `mutation/<pid>/` |
| `final_tables_588.py` | `results/final588_tables.{md,json}`, `results/bench588_pids.txt` |
| `assemble_final_dataset.py` | `final_dataset/` |

Of the 1,212 pool programs, 526 have a masked region that no input executes, 86 fail in the execution
environment, 4 have a generator that fails validation and 8 yield fewer than 200 qualifying inputs; 588 remain.
`results/final588_tables.md` and `logs/seed_check_all_venvprog.json` give the breakdown, and `dead_regions/`
analyses the 526.

`generate_1212.py`, `judge_1212.py` and the model clients in `scripts/` produced the baseline in
`baseline_results/`. `pool_1212_export_note.txt` is the note written when the pool was exported and
`SHA256SUMS` lists the digests of the files under `tasks/`.
