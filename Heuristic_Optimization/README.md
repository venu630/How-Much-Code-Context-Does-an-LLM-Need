# Choosing Context Removals

This folder contains code and saved results for choosing which kinds of code context to remove together.

- **TMEB:** remove as many tokens as possible within an error limit.
- **EMTT:** keep error as low as possible while meeting a token-removal target.

| Folder | Contents |
|---|---|
| `common95/` | Experiments on the 95 common problems. |
| `per_model/` | Experiments on each model’s solved problems. |
| `runtime/` | Time taken by the selection methods. |

Inside each experiment folder, `inputs/` contains the input data, `scripts/` contains the code, and `results/` contains the saved selections. `milp/` contains exact-solver comparisons.

Scripts retain original server paths and need local configuration before running.
