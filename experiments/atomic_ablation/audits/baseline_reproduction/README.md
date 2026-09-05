# Baseline-evaluator reproduction audit

This audit re-ran the frozen baseline evaluator over a sample of the 56
common-solved tasks to confirm that the ablation evaluator reproduces the
baseline verdicts exactly. Its findings are
`../baseline_evaluator_reproduction_details.jsonl` and
`../baseline_evaluator_reproduction_report.txt`.

The per-task `offline_screening_result.json` records are retained for all four
models. The reconstructed program files (`solution_*.py`) and extraction
fragments (`fragment_*.pyfrag`) are model-generated text, so under this
package's redistribution policy they are retained for **Qwen only** and removed
for Claude, GPT and GLM. See `../../../../exclusions/EXCLUDED_ARTIFACTS.md`.
