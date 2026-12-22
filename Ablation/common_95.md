# Ablation Results — Common 95 problems

Each strategy is applied separately.

Error = percentage of previously solved problems that fail after removal. Tokens removed = percentage of code tokens removed.

| Strategy | Qwen error % | Qwen tokens % | Claude error % | Claude tokens % | GPT error % | GPT tokens % | GLM error % | GLM tokens % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Imports | 7.37 | 2.41 | 4.21 | 2.25 | 9.47 | 2.46 | 11.58 | 2.45 |
| Globals | 20.00 | 5.53 | 20.00 | 5.27 | 20.00 | 5.25 | 21.05 | 5.34 |
| Signatures | 33.68 | 9.29 | 13.68 | 9.85 | 17.89 | 9.30 | 28.42 | 9.40 |
| Conditionals | 22.11 | 9.21 | 21.05 | 9.23 | 17.89 | 9.17 | 33.68 | 9.27 |
| Loops | 18.95 | 6.75 | 20.00 | 6.74 | 22.11 | 6.72 | 35.79 | 6.80 |
| I/O | 24.21 | 2.89 | 26.32 | 3.24 | 46.32 | 2.92 | 46.32 | 2.93 |
| Control | 18.95 | 7.80 | 14.74 | 7.22 | 24.21 | 7.77 | 38.95 | 7.88 |
| Operations | 58.95 | 25.73 | 41.05 | 22.78 | 52.63 | 25.30 | 76.84 | 25.70 |
| Comments | 10.53 | 13.26 | 7.37 | 12.82 | 7.37 | 13.43 | 8.42 | 13.33 |
| Blanks | 4.21 | 0.33 | 4.21 | 0.64 | 9.47 | 0.37 | 6.32 | 0.34 |
| Whitespace | 8.42 | 3.19 | 3.16 | 1.41 | 8.42 | 3.14 | 10.53 | 3.23 |

All four models use the same 95 problems.
