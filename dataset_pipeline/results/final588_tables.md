# final588 tables (20261114T203141Z)

## funnel
- benchmark (accepted strategy, mask reached, 200 inputs): 588
- accepted strategy, mask never executed (declared unreachable): 526
- rejected strategy: original program fails in the execution environment (fractions.gcd removed in Python 3.9): 70
- rejected strategy: original program fails in the execution environment (missing module): 8
- accepted strategy, mask reached, but fewer than 200 covering inputs after 10,000 draws: 8
- rejected strategy: original program fails in the execution environment (other error): 8
- rejected strategy: <80% of drawn inputs run cleanly: 4

## accuracy on 588
| model | correct | % | If | For | While | first | middle | last | syntax fail | timeouts left |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-Coder-Next | 205/588 | 34.9 | 77/215 | 67/216 | 61/157 | 83/179 | 41/145 | 81/264 | 18 | 17 |
| GLM-4.5-Air | 161/588 | 27.4 | 54/215 | 55/216 | 52/157 | 67/179 | 32/145 | 62/264 | 15 | 17 |
| Claude Sonnet 4.6 | 309/588 | 52.6 | 107/215 | 107/216 | 95/157 | 108/179 | 69/145 | 132/264 | 21 | 17 |
| GPT-5.4-mini | 200/588 | 34.0 | 72/215 | 69/216 | 59/157 | 73/179 | 46/145 | 81/264 | 22 | 31 |

## verdict at k
| model | 5 | 10 | 20 | 50 | 100 | 200 |
|---|---|---|---|---|---|---|
| Qwen3-Coder-Next | 235 | 212 | 211 | 209 | 207 | 205 |
| GLM-4.5-Air | 188 | 175 | 173 | 167 | 162 | 161 |
| Claude Sonnet 4.6 | 344 | 322 | 318 | 314 | 312 | 309 |
| GPT-5.4-mini | 230 | 212 | 207 | 203 | 200 | 200 |

## wrong reasons
- Qwen3-Coder-Next: {'output mismatch': 279, 'runtime error': 74, 'timeout': 12, 'syntax error (no runnable variant)': 18} agree-hist {'0': 116, '100-189': 85, '190-198': 10, '1-99': 170, '199': 2}
- GLM-4.5-Air: {'output mismatch': 275, 'syntax error (no runnable variant)': 15, 'runtime error': 128, 'timeout': 9} agree-hist {'100-189': 74, '0': 155, '1-99': 188, '190-198': 9, '199': 1}
- Claude Sonnet 4.6: {'output mismatch': 200, 'runtime error': 48, 'timeout': 10, 'syntax error (no runnable variant)': 21} agree-hist {'0': 81, '100-189': 76, '190-198': 12, '1-99': 108, '199': 2}
- GPT-5.4-mini: {'runtime error': 75, 'output mismatch': 271, 'timeout': 20, 'syntax error (no runnable variant)': 22} agree-hist {'0': 123, '1-99': 164, '100-189': 88, '190-198': 11, '199': 2}

## cross-model
{
 "n_models_correct_hist": {
  "3": 80,
  "4": 95,
  "0": 240,
  "1": 91,
  "2": 82
 },
 "all_four": 95,
 "none": 240,
 "union": 348,
 "pairwise_both_correct": {
  "qwen&glm": 126,
  "qwen&claude": 177,
  "qwen&gpt": 141,
  "glm&claude": 149,
  "glm&gpt": 124,
  "claude&gpt": 175
 },
 "only_model": {
  "qwen": 10,
  "glm": 1,
  "claude": 71,
  "gpt": 9
 },
 "all_four_by_node_type": {
  "If": 32,
  "While": 29,
  "For": 34
 },
 "none_by_node_type": {
  "For": 96,
  "If": 90,
  "While": 54
 }
}

## mutation
{
 "n_ok": 588,
 "mutants_total": 15069,
 "mutants_median": 30.0,
 "mutants_30": 307,
 "mutants_lt5": 2,
 "killed_total": 12793,
 "score_mean": 0.846,
 "score_median": 0.9,
 "score_q1": 0.789,
 "score_q3": 0.967,
 "score_1": 144,
 "score_ge09": 324,
 "score_lt05": 42,
 "score_min": 0.0,
 "score_hist": {
  "[0.75,0.9)": 148,
  "1.0": 144,
  "[0.9,1)": 180,
  "[0.5,0.75)": 74,
  "<0.5": 42
 },
 "killed_first5_share": 90.0,
 "killed_first20_share": 97.3,
 "killed_first50_share": 98.6,
 "tasks_max_first_kill_ge50": 86,
 "tasks_max_first_kill_ge100": 46,
 "max_first_kill_median": 5,
 "score_by_node_type": {
  "If": 0.792,
  "For": 0.883,
  "While": 0.868
 },
 "seconds_total": 16195
}

## inputs
{
 "kept_all_200": 588,
 "drawn_median": 500.0,
 "drawn_max": 1500,
 "batches_1": 575,
 "distinct_outputs_median": 93.0,
 "distinct_outputs_lt10": 51,
 "distinct_outputs_200": 37,
 "distinct_outputs_hist": {
  "50-149": 276,
  "150-200": 145,
  "10-49": 116,
  "2-9": 47,
  "1": 4
 },
 "from_examples_total": 4887,
 "from_codenet_total": 1,
 "from_drawn_total": 112712,
 "example_median": 9.0,
 "clean_rate_median": 0.993,
 "mask_hit_rate_median": 1.0,
 "mask_hit_rate_lt50": 11,
 "seconds_total": 15711,
 "strategy_rounds_bench": {
  "1": 566,
  "2": 22
 },
 "kept_lt200": []
}
