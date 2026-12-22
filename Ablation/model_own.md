# Ablation Results — Each model’s solved problems

Each strategy is applied separately.

Error = percentage of previously solved problems that fail after removal. Tokens removed = percentage of code tokens removed.

| Strategy | Qwen error % | Qwen tokens % | Claude error % | Claude tokens % | GPT error % | GPT tokens % | GLM error % | GLM tokens % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Imports | 8.78 | 2.62 | 10.68 | 2.25 | 19.00 | 2.71 | 15.53 | 2.49 |
| Globals | 27.80 | 6.14 | 22.98 | 5.38 | 23.50 | 5.29 | 26.09 | 5.69 |
| Signatures | 42.44 | 8.23 | 24.60 | 8.79 | 33.50 | 8.75 | 42.86 | 8.78 |
| Conditionals | 29.27 | 9.97 | 33.01 | 9.78 | 28.00 | 9.79 | 46.58 | 9.73 |
| Loops | 33.17 | 6.63 | 29.45 | 6.54 | 29.00 | 6.58 | 50.31 | 6.81 |
| I/O | 26.83 | 2.76 | 29.77 | 2.81 | 43.50 | 2.75 | 54.04 | 2.74 |
| Control | 27.32 | 6.97 | 22.98 | 6.45 | 38.50 | 7.55 | 47.83 | 7.53 |
| Operations | 67.32 | 26.39 | 55.66 | 24.95 | 62.50 | 25.97 | 83.85 | 25.94 |
| Comments | 11.22 | 12.68 | 15.53 | 12.17 | 15.00 | 12.94 | 19.88 | 12.75 |
| Blanks | 8.78 | 0.27 | 13.27 | 0.47 | 15.50 | 0.28 | 14.91 | 0.28 |
| Whitespace | 10.24 | 3.37 | 11.00 | 1.81 | 12.00 | 3.32 | 18.01 | 3.32 |

Problem counts: Qwen 205, Claude 309, GPT 200, GLM 161.
