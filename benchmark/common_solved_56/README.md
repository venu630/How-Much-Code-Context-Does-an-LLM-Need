# Common-Solved Kit

A self-contained working set: 56 masked code-completion tasks that **all four
baseline models solved 5/5**, plus the full evaluation pipeline.

Every path inside the kit is resolved relative to the kit root, so it can be
copied or moved without editing any code.

```
common_solved_kit/
├── dataset/                     56 tasks + manifest.jsonl + provenance.json
├── prompts/<task_id>/prompt.txt exactly what is sent to a model
├── manifest_with_prompts.jsonl  what the generators and evaluators consume
├── manifest_pilot6.jsonl        6-task smoke set, 2 per node type
├── configs/{qwen,claude,gpt,glm}.json
├── baseline_generations/<model>/<task_id>/   frozen reference responses
├── scripts/
└── experiments/                 created by your runs
```

## Provenance

Derived from the 454-task benchmark by taking the tasks every one of the four
baseline models completed successfully. Task directories were copied byte for
byte and digest-verified; original task identifiers are preserved, so any task
traces back to its record in the full run. Each manifest row carries per-model
evidence: model identifier, score, winning extraction candidate, and the raw
response that earned inclusion.

Composition: `If` 22, `For` 10, `While` 24 · first third 25, middle 14, last 17.

**Known bias.** Requiring agreement from all four models makes every model's
weakness an exclusion criterion, so the subset is *not* representative of the
source benchmark: `For` falls from 37.2% to 17.9%, and last-third masks from
45.2% to 30.4%. With 10 `For` tasks, a single task moves that cell by 10 points.
Use this set to establish that baseline competence exists, not to make claims
about construct difficulty.

## Quick start

```bash
cd /ourdisk/hpc/synergy/research6302/dont_archive/common_solved_kit
source ~/paper_a/bin/activate

python scripts/self_check.py          # verify the kit is intact
```

Generate and evaluate:

```bash
python scripts/generate_qwen.py --all           # local, needs ollama
python scripts/evaluate_qwen.py --all

python scripts/generate_claude.py --all         # needs ANTHROPIC_API_KEY
python scripts/evaluate_claude.py --all
```

Smoke test on 6 tasks first:

```bash
python scripts/generate_qwen.py --manifest manifest_pilot6.jsonl --all
python scripts/evaluate_qwen.py  --manifest manifest_pilot6.jsonl --all
```

Replay the shipped baseline without calling any model:

```bash
python scripts/evaluate_claude.py --all --force \
    --raw-dir baseline_generations/claude --out-suffix _replay
```

## What the numbers should be

Every model scores **56/56** on `baseline_generations/`. That is the point of
the fixture: if a change to the extractor, the evaluator, or the Python version
drops any model below 56, the change altered evaluation behaviour. `self_check.py`
asserts this and exits non-zero on failure.

## Evaluation semantics

Extraction is **unified across all four models**: the union of the original
per-model candidate sets, applied identically to every model. Per-model
extraction was removed because it made extraction a confound in the comparison.

For each task the completion is extracted, spliced in place of `[MASK]`, the
whole program is parsed with `ast`, then executed once per test with stdin piped
and an 8-second timeout. A test passes when the exit status is zero and stdout
matches after normalisation (whole string stripped, each line right-stripped);
a non-zero exit fails the test regardless of output. A task counts as correct
only at 5/5. Each response is expanded into several candidate reindentations and
the highest-scoring candidate is reported — an upper bound over formatting
recovery, applied identically to every model.

## Credentials

No credential is stored in the kit. The Claude and GPT generators read
`ANTHROPIC_API_KEY` / `OPENAI_API_KEY` from the environment, loading them from
the absolute path recorded in the config, or from `--env-file`. An existing
environment variable always wins.

## Regenerating prompts

`scripts/build_prompts.py` rebuilds `prompts/` and the manifests from
`dataset/`. It refuses to silently overwrite a differing prompt without
`--force`, so an accidental template change cannot pass unnoticed.

## What is private

Model-facing: `description.json` and `masked.py` only.
Withheld: `ground_truth.py`, `original.py`, `tests.json`, `metadata.json`.
