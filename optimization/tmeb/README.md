# TMEB — Token Maximisation under an Error Budget

    maximise   sum_{i in S} t_i        subject to   E_beta(S) <= E

## Implementations

| Method | File | Entry point |
|---|---|---|
| Greedy heuristic (Ceiling-Sweep Greedy, Algorithm 1) | `../heuristics/run_heuristics.py` and the three per-model variants | `tmeb(beta, budget)` |
| Greedy heuristic, shared library form | `../milp/optimizers_v1.py` | `tmeb_floor_sweep(items, beta, budget)` |
| Exact MILP | `../milp/optimizers_v1.py` | `milp_tmeb(items, beta, budget)` |
| Exact MILP, cardinality-dependent beta | `../milp/optimizers_nominal_v1.py` | `milp_tmeb_nominal(items, a, b, budget)` |
| Exhaustive enumeration | `../milp/optimizers_v1.py` | `brute_force_tmeb(items, beta, budget)` |

At `beta = 0` the sweep is bypassed for the exact boundary rule.

## Results

* Full `5 x 5` grids: `../results/<model>/<model>_tmeb_heuristic_results.csv`
* Selected sets: `../results/<model>/<model>_tmeb_selection_matrix.csv`
* Achieved token reduction: `../results/<model>/<model>_tmeb_tokenpct_matrix.csv`
* Exact vs heuristic: `../exhaustive_validation/qwen_tmeb_exact_vs_heuristic.csv`
* Budgets used in the surrogate study: `../results/qwen_surrogate_optimization/qwen_tmeb_budgets.csv`
* Empirical execution of the selected sets: `../../experiments/empirical_validation/qwen_tmeb_budget5_empirical/` and the 10, 20, 30, 60 and sweep siblings
