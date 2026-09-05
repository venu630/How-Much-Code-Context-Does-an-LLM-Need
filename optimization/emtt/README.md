# EMTT — Error Minimisation under a Token Target

    minimise   E_beta(S)               subject to   sum_{i in S} t_i >= T_target

## Implementations

| Method | File | Entry point |
|---|---|---|
| Greedy heuristic (Marginal-Cost Greedy Covering, Algorithm 2) | `../heuristics/run_heuristics.py` and the three per-model variants | `emtt(beta, target_tokens)` |
| Greedy heuristic, shared library form | `../milp/optimizers_v1.py` | `emtt_floor_sweep(items, beta, target)` |
| Exact MILP | `../milp/optimizers_v1.py` | `milp_emtt(items, beta, target)` |
| Exact MILP, cardinality-dependent beta | `../milp/optimizers_nominal_v1.py` | `milp_emtt_nominal(items, a, b, target)` |
| Exhaustive enumeration | `../milp/optimizers_v1.py` | `brute_force_emtt(items, beta, target)` |

## Results

* Full `5 x 5` grids: `../results/<model>/<model>_emtt_heuristic_results.csv`
* Selected sets: `../results/<model>/<model>_emtt_selection_matrix.csv`
* Predicted combined error: `../results/<model>/<model>_emtt_error_matrix.csv`
* Exact vs heuristic: `../exhaustive_validation/qwen_emtt_exact_vs_heuristic.csv`
* Targets used in the surrogate study: `../results/qwen_surrogate_optimization/qwen_emtt_targets.csv`
* Empirical execution of the selected sets: `../../experiments/empirical_validation/qwen_emtt_target2_empirical/` and the 5, 10, 20, 30, 40 and 50 siblings
