# Optimisation code

The optimisation implementations are kept together with their inputs and
results under [`../../optimization/`](../../optimization/), so that the
heuristic, MILP and exhaustive code sit next to the data they were run on.
This directory holds no second copy.

| What | Where |
|---|---|
| TMEB and EMTT greedy heuristics (per model) | `../../optimization/heuristics/run_heuristics*.py` |
| TMEB and EMTT MILP, brute force, floor-sweep heuristics | `../../optimization/milp/optimizers_v1.py` |
| Cardinality-decomposed MILP for a `|S|`-dependent beta | `../../optimization/milp/optimizers_nominal_v1.py` |
| Exact ground truth vs MILP vs heuristic driver | `../../optimization/milp/stage16_17_optimize_v1.py` |
| MILP-vs-heuristic runtime benchmark (HiGHS) | `../../optimization/milp/benchmark_runtime.py` |
| Optimiser self-tests | `../../optimization/exhaustive_validation/test_optimizers_v1.py` |
