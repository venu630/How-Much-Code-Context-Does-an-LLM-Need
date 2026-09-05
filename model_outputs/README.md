# Model outputs

This directory separates two different things.

## `evaluation_records/`

Reconstructed program files and extraction fragments retained for **Qwen**, the
model whose licence permits redistribution.

The *primary* per-task evaluation records — the structured verdicts the paper's
numbers are computed from — are **not** here. They live with the experiment
that produced them, for all four models:

| Experiment | Per-task evaluation records |
|---|---|
| Baseline, 454 tasks | `../experiments/baseline/<model>/evaluation_unified/<model>_offline_screening_results.jsonl` |
| Atomic ablation, 11 x 4 x 56 | `../experiments/atomic_ablation/evaluation/<model>/<category>/results.jsonl` |
| Atomic ablation, joined long form | `../experiments/atomic_ablation/results/ablation_results_long.{csv,jsonl}` |
| Combination experiments | `../experiments/combinations/*/evaluation/<subset>/results.jsonl` |
| Empirical validation | `../experiments/empirical_validation/*/evaluation/**/results.jsonl` |

## `raw_outputs/`

Verbatim model completions. **Qwen only.** See `redistribution_evidence/` for
the licence this rests on, and `../exclusions/EXCLUDED_ARTIFACTS.md` for the
decision for each of the other three models.

Layout: `raw_outputs/qwen/<experiment>/.../raw_completion.txt`, one file per
generated instance, alongside the run indices. The matching request parameters,
token usage and timings for the same instance are in the experiment's own
`generation_metadata/` tree — released for all four models, because it contains
no model-generated text.

## `redistribution_evidence/`

The documentation the inclusion decision rests on:

* `qwen3-coder-next_q8_0_LICENSE.txt` — the Apache License 2.0 block embedded in
  the model package, as emitted by `ollama show ... --license`.
* `qwen3-coder-next_q8_0_modelfile.txt` — a provenance note for the model tag.
