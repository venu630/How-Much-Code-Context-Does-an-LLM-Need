# Baseline Results

Models receive the full code context. A solution is correct only if it passes all 200 inputs.

| Model | Correct out of 588 | Accuracy % |
|---|---:|---:|
| Claude Sonnet 4.6 | 309 | 52.6 |
| Qwen3-Coder-Next Q8_0 | 205 | 34.9 |
| GPT-5.4-mini | 200 | 34.0 |
| GLM-4.5-Air Q5_K_M | 161 | 27.4 |

Numbers below show correct solutions, followed by accuracy in parentheses.

| Model | If (215) | For (216) | While (157) |
|---|---:|---:|---:|
| Claude Sonnet 4.6 | 107 (49.8%) | 107 (49.5%) | 95 (60.5%) |
| Qwen3-Coder-Next Q8_0 | 77 (35.8%) | 67 (31.0%) | 61 (38.9%) |
| GPT-5.4-mini | 72 (33.5%) | 69 (31.9%) | 59 (37.6%) |
| GLM-4.5-Air Q5_K_M | 54 (25.1%) | 55 (25.5%) | 52 (33.1%) |

Mask position means where the missing code appears in the program.

| Model | First third (179) | Middle third (145) | Last third (264) |
|---|---:|---:|---:|
| Claude Sonnet 4.6 | 108 (60.3%) | 69 (47.6%) | 132 (50.0%) |
| Qwen3-Coder-Next Q8_0 | 83 (46.4%) | 41 (28.3%) | 81 (30.7%) |
| GPT-5.4-mini | 73 (40.8%) | 46 (31.7%) | 81 (30.7%) |
| GLM-4.5-Air Q5_K_M | 67 (37.4%) | 32 (22.1%) | 62 (23.5%) |

Of the 588 problems, 348 are solved by at least one model, 240 by none, and 95 by all four. The common 95 contain 32 `if`, 34 `for`, and 29 `while` masks.

Using only the first 5 inputs would incorrectly accept these additional solutions:

| Model | Incorrect solutions accepted |
|---|---:|
| Claude | 35 |
| Qwen | 30 |
| GPT | 30 |
| GLM | 27 |
