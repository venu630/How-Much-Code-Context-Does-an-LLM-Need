# Baseline results (Section 4.4)

The four models' full-context completions on the 1,212 pool programs and their verdicts. The 588 benchmark
problems are those listed in `final_dataset/problem_ids.txt`.

| Path | Contents |
|---|---|
| `generation/<family>/<task>/` | `raw_completion.txt` and `generation_metadata.json` (request parameters, prompt digest, timing). |
| `judge/<family>/<task>/result.json` | Best extraction variant, the 200-input agreement vector, `verdict_at_k` for k = 5, 10, 20, 50, 100, 200, timeout rechecks; the spliced program is beside it. |
| `results/judge_<family>.jsonl` | The per-task records in one file per model. |
| `results/final588_tables.{md,json}` | Table 2, the verdict-at-k counts, failure reasons, the cross-model overlap (348 solved by at least one model, 240 by none, 95 by all four). |
| `configs/` | Generation config per model. |
| `audits/` | Determinism re-generations of the two local models. |
| `logs/` | Generation, judging and timeout-recheck logs. |

The scripts that produced these files are `generate_1212.py`, `judge_1212.py` and `final_tables_588.py` in
`dataset_pipeline/scripts/`.
