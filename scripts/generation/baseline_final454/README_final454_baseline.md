# Final-454 four-model baseline

New, versioned scripts for the 454-task benchmark. Nothing under
`old_dataset_198/` is read-write; every file there is treated as frozen.

Benchmark: `data/final_benchmark/new_5M_maskcovered_dataset` (read-only)
Configuration: `configs/*_final454_baseline.json`
Credentials: `configs/secrets/*.env` (mode 600, directory mode 700)

## Script inventory and derivation

| New script | Derived from | Role |
|---|---|---|
| `common_final454.py` | new | config loading, manifest and tests reading, secret loading |
| `build_extractors_final454.py` | new | copies the extractors verbatim out of the frozen final-198 scripts |
| `50_prepare_prompts_final454.py` | `30_prepare_qwen_final198.py` | builds prompts, prepared manifest, pilot manifest |
| `55_preflight_final454.py` | `16_final_audit.py` in spirit; new implementation | read-only benchmark preflight |
| `51a_extract_qwen_final454.py` | `31a_screen_qwen_final198_pilot_online.py` | GENERATED, verbatim |
| `52a_extract_gpt54mini_final454.py` | `32a_screen_gpt54mini_final198_pilot_online.py` | GENERATED, verbatim |
| `53a_extract_claude46_final454.py` | `33a_screen_claude46_final198_pilot_online.py` | GENERATED, verbatim |
| `54a_extract_glm45air_final454.py` | `34a_screen_glm45air_final198_pilot_online.py` | GENERATED, verbatim |
| `51b_generate_qwen_final454_raw.py` | `31b_generate_qwen_final198_raw.py` | Qwen generation |
| `52b_generate_gpt54mini_final454_raw.py` | `32b_generate_gpt54mini_final198_raw.py` | GPT generation |
| `53b_generate_claude46_final454_raw.py` | `33b_generate_claude46_final198_raw.py` | Claude generation |
| `54b_generate_glm45air_final454_raw.py` | `34b_generate_glm45air_final198_raw.py` | GLM generation |
| `evaluate_final454_common.py` | the four final-198 `*c_evaluate_*_saved.py`, which were copies of one another | shared evaluation driver |
| `51c/52c/53c/54c_evaluate_*_final454_saved.py` | `31c/32c/33c/34c_evaluate_*_final198_saved.py` | thin per-model entry points |
| `run_*_final454_full.sh` | `41d/40d/37b` pilot shells | full-run wrappers, tmux for the two local models |

## Methodological changes, and why each was necessary

1. **Prompt: the `Additional specification notes:` section is removed.**
   The final-454 `description.json` has no `notes_for_uncertainty` field.
   Every other prompt line is byte-identical to the final-198 template.
   Approved during Stage 3.

2. **`tests.json` key rename handled at the boundary.**
   final-198: a bare JSON list with key `input`.
   final-454: an object `{task_id, test_count, tests: [...]}` with key `stdin`.
   `common_final454.load_tests` renames `stdin` to `input`, which keeps
   `evaluate_variant` byte-identical to the final-198 function. Without this
   every test would have run on empty stdin and silently failed.

3. **Manifest field names.** `task_id` replaces `selected_task_id`,
   `tests_path` replaces `tests_json`.

4. **Prompts are written outside the benchmark**, under
   `experiments/final454_prompts/`. The final-198 preparation script wrote
   prompt files into the task directories and copied descriptions into the
   dataset. The final-454 benchmark is not modified.

5. **Absolute paths in the prepared manifest**, removing the final-198
   requirement that every downstream script run with `cwd = PROJECT_ROOT`.

6. **Decoding parameters come from `configs/`** rather than argparse
   literals. The values are identical to the recovered final-198 defaults.

7. **Qwen generation timing is recorded.** The final-198 Qwen generator
   captured no timings, so its generation-time statistics were unreportable.
   Additive metadata only.

8. **GLM verifies the served model and quantization** against the ollama tag
   list before the first request, and defaults to port 11434 as recorded in
   the final-198 generation report rather than the 11439 named in the old
   `glm45_air.env`, which is not listening.

9. **Generators refuse a model mismatch.** If the resolved model name differs
   from the configuration the run aborts, so a model cannot be substituted
   silently.

10. **The evaluation report adds** node-type accuracy, mask-position accuracy
    and failure-mode counts. Reporting only; no pass or fail decision changes.

11. **The pilot manifest holds six tasks**, two per node type across mask
    positions, rather than the final-198 nine.

## Deliberately unchanged

- Decoding parameters per model, including which parameters are omitted.
- The four model-specific extractors, copied verbatim with SHA-256 digests
  recorded in each generated module header. Qwen keeps its four variants;
  Claude keeps its longest-fence and prose-scoring extractor; GPT and GLM
  keep their seven variants.
- Best-variant selection by `(passed_tests, syntax_ok, -len(syntax_error))`.
  This is an oracle maximum over extraction variants and is preserved from
  the final-198 methodology rather than corrected.
- `ast.parse` syntax check, 8 second per-test execution timeout, normalised
  stdout comparison, non-zero exit counted as failure, 5 of 5 to pass.
- No script-level retry. The Anthropic and OpenAI SDK defaults of two
  implicit retries are left in place, as in final-198.
- Sequential execution, one task at a time.
- Resume by skipping tasks that already have `raw_completion.txt` and
  `generation_metadata.json`.

## Order of operations

```bash
cd /ourdisk/hpc/synergy/research6302/dont_archive/dataset
source ~/paper_a/bin/activate

python scripts/baseline_final454/build_extractors_final454.py
python scripts/baseline_final454/55_preflight_final454.py
python scripts/baseline_final454/50_prepare_prompts_final454.py
python scripts/baseline_final454/55_preflight_final454.py   # now includes prompt privacy

# pilots
python scripts/baseline_final454/51b_generate_qwen_final454_raw.py \
    --manifest experiments/final454_prompts/manifest_final454_pilot6.jsonl --all
python scripts/baseline_final454/51c_evaluate_qwen_final454_saved.py \
    --manifest experiments/final454_prompts/manifest_final454_pilot6.jsonl --all

# full runs
tmux new -s qwen454 -d "bash scripts/baseline_final454/run_qwen_final454_full.sh"
bash scripts/baseline_final454/run_claude_final454_full.sh
bash scripts/baseline_final454/run_gpt_final454_full.sh
tmux new -s glm454 -d "bash scripts/baseline_final454/run_glm_final454_full.sh"

# evaluation
python scripts/baseline_final454/51c_evaluate_qwen_final454_saved.py --all
python scripts/baseline_final454/52c_evaluate_gpt54mini_final454_saved.py --all
python scripts/baseline_final454/53c_evaluate_claude46_final454_saved.py --all
python scripts/baseline_final454/54c_evaluate_glm45air_final454_saved.py --all
```
