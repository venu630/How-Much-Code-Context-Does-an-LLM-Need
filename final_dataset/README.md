# FIM: the 588-problem fill-in-the-middle benchmark

Each folder under `problems/` is one problem, named `task_<index>_<CodeNet problem id>`.

| File | Contents |
|---|---|
| `original.py` | The accepted human-written CodeNet solution. Its behaviour is the oracle. |
| `masked.py` | The same program with one complete `if`, `for` or `while` statement of 10 to 20 lines replaced by a single `[MASK]` line. |
| `ground_truth.py` | The removed lines, exactly as they were. |
| `statement.txt` | The official problem statement in English. |
| `prompt.txt` | The full-context prompt given to the models: statement, masked program, instruction. |
| `metadata.json` | CodeNet problem and submission ids, mask type, line numbers, position, digests. |
| `input_generator.py` | The input generator: an `EXAMPLES` list and a Hypothesis strategy. |
| `inputs.jsonl` | 200 inputs. Each record has `input`, `expected_output` (the output of `original.py`), `origin` and `mask_lines_hit`. |
| `inputs_summary.json` | How many inputs were drawn, kept and rejected. |
| `mutation/` | `mutants/mNNN.py` (up to 30 mutants of the masked region), `results.json` (first input that detects each mutant), `summary.json` (mutation score). |

`manifest.jsonl` has one record per problem and `problem_ids.txt` the 588 CodeNet problem ids.

## Scoring a completion

Replace the `[MASK]` line of `masked.py` by the completion, run the program on the `input` of every record of
`inputs.jsonl`, and compare its standard output with `expected_output`. The completion is correct only when all
200 outputs agree. The study ran programs with Python 3.12.3, numpy 2.5.4, scipy 1.18.1, numba 0.68.1,
networkx 3.7 and sortedcontainers, `PYTHONHASHSEED=0`, and an 8-second limit per input. The extraction and
splicing rules used in the paper are in `common_dataset/scripts/common_kit.py`.

## Composition

| | If | For | While | Total |
|---|---|---|---|---|
| Problems | 215 | 216 | 157 | 588 |

179 masks lie in the first third of the program, 145 in the middle third and 264 in the last third. The
benchmark has 117,600 inputs and 15,069 mutants, of which the inputs detect 12,793.

`inputs.jsonl` of problem p03230 is gzip-compressed because of its size; `gunzip -k` restores it.

## Provenance

The folder is a copy of the accepted problems of `dataset_pipeline/`, made by
`dataset_pipeline/scripts/assemble_final_dataset.py`. Running that script with `--verify` checks every copy
against its source, the byte-exact reconstruction of `original.py` from `masked.py` and `ground_truth.py`, and
the 200 inputs of each problem. The programs come from Project CodeNet (CDLA-Permissive-2.0).
