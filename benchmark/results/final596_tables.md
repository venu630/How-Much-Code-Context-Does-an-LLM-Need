# final596 tables (20261113T200551Z)

## funnel
- benchmark (accepted strategy, mask reached, 200 inputs): 596
- accepted strategy, mask never executed (declared unreachable): 526
- rejected strategy: original program fails in the execution environment (fractions.gcd removed in Python 3.9): 70
- rejected strategy: original program fails in the execution environment (missing module): 8
- rejected strategy: original program fails in the execution environment (other error): 8
- rejected strategy: <80% of drawn inputs run cleanly: 4

## accuracy on 596
| model | correct | % | If | For | While | first | middle | last | syntax fail | timeouts left |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-Coder-Next | 207/596 | 34.7 | 79/217 | 67/221 | 61/158 | 84/180 | 42/148 | 81/268 | 18 | 17 |
| GLM-4.5-Air | 164/596 | 27.5 | 56/217 | 56/221 | 52/158 | 68/180 | 34/148 | 62/268 | 15 | 17 |
| Claude Sonnet 4.6 | 312/596 | 52.3 | 109/217 | 108/221 | 95/158 | 109/180 | 70/148 | 133/268 | 21 | 17 |
| GPT-5.4-mini | 201/596 | 33.7 | 73/217 | 69/221 | 59/158 | 73/180 | 47/148 | 81/268 | 23 | 31 |

## verdict at k
| model | 5 | 10 | 20 | 50 | 100 | 200 |
|---|---|---|---|---|---|---|
| Qwen3-Coder-Next | 237 | 214 | 213 | 211 | 209 | 207 |
| GLM-4.5-Air | 191 | 178 | 176 | 170 | 165 | 164 |
| Claude Sonnet 4.6 | 348 | 325 | 321 | 317 | 315 | 312 |
| GPT-5.4-mini | 231 | 213 | 208 | 204 | 201 | 201 |

## wrong reasons
- Qwen3-Coder-Next: {'output mismatch': 284, 'runtime error': 75, 'timeout': 12, 'syntax error (no runnable variant)': 18} agree-hist {'0': 118, '100-189': 85, '190-198': 10, '1-99': 174, '199': 2}
- GLM-4.5-Air: {'output mismatch': 279, 'syntax error (no runnable variant)': 15, 'runtime error': 129, 'timeout': 9} agree-hist {'100-189': 74, '0': 157, '1-99': 191, '190-198': 9, '199': 1}
- Claude Sonnet 4.6: {'output mismatch': 204, 'runtime error': 49, 'timeout': 10, 'syntax error (no runnable variant)': 21} agree-hist {'0': 82, '100-189': 76, '190-198': 12, '1-99': 112, '199': 2}
- GPT-5.4-mini: {'runtime error': 76, 'output mismatch': 276, 'timeout': 20, 'syntax error (no runnable variant)': 23} agree-hist {'0': 126, '1-99': 168, '100-189': 88, '190-198': 11, '199': 2}

## cross-model
{
 "n_models_correct_hist": {
  "3": 81,
  "4": 96,
  "0": 244,
  "1": 93,
  "2": 82
 },
 "all_four": 96,
 "none": 244,
 "union": 352,
 "pairwise_both_correct": {
  "qwen&glm": 128,
  "qwen&claude": 179,
  "qwen&gpt": 142,
  "glm&claude": 151,
  "glm&gpt": 125,
  "claude&gpt": 176
 },
 "only_model": {
  "qwen": 10,
  "glm": 2,
  "claude": 72,
  "gpt": 9
 },
 "all_four_by_node_type": {
  "If": 33,
  "While": 29,
  "For": 34
 },
 "none_by_node_type": {
  "For": 99,
  "If": 90,
  "While": 55
 }
}

## mutation
{
 "n_ok": 596,
 "mutants_total": 15280,
 "mutants_median": 30.0,
 "mutants_30": 312,
 "mutants_lt5": 2,
 "killed_total": 12969,
 "score_mean": 0.846,
 "score_median": 0.9,
 "score_q1": 0.789,
 "score_q3": 0.967,
 "score_1": 147,
 "score_ge09": 328,
 "score_lt05": 42,
 "score_min": 0.0,
 "score_hist": {
  "[0.75,0.9)": 149,
  "1.0": 147,
  "[0.9,1)": 181,
  "[0.5,0.75)": 77,
  "<0.5": 42
 },
 "killed_first5_share": 90.0,
 "killed_first20_share": 97.4,
 "killed_first50_share": 98.6,
 "tasks_max_first_kill_ge50": 87,
 "tasks_max_first_kill_ge100": 47,
 "max_first_kill_median": 5,
 "score_by_node_type": {
  "If": 0.79,
  "For": 0.884,
  "While": 0.868
 },
 "seconds_total": 16335
}

## inputs
{
 "kept_all_200": 588,
 "drawn_median": 500.0,
 "drawn_max": 10275,
 "batches_1": 575,
 "distinct_outputs_median": 92.0,
 "distinct_outputs_lt10": 55,
 "distinct_outputs_200": 37,
 "distinct_outputs_hist": {
  "50-149": 278,
  "150-200": 146,
  "10-49": 117,
  "2-9": 50,
  "1": 5
 },
 "from_examples_total": 4938,
 "from_codenet_total": 1,
 "from_drawn_total": 113428,
 "example_median": 9.0,
 "clean_rate_median": 0.993,
 "mask_hit_rate_median": 1.0,
 "mask_hit_rate_lt50": 12,
 "seconds_total": 16244,
 "strategy_rounds_bench": {
  "1": 573,
  "2": 23
 },
 "kept_lt200": [
  [
   "p02592",
   1,
   10000
  ],
  [
   "p03558",
   55,
   10000
  ],
  [
   "p02751",
   69,
   10125
  ],
  [
   "p03088",
   94,
   10070
  ],
  [
   "p02880",
   99,
   10152
  ],
  [
   "p03213",
   99,
   10105
  ],
  [
   "p02713",
   151,
   10138
  ],
  [
   "p03281",
   199,
   10275
  ]
 ]
}
