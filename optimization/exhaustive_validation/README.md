# Exhaustive / exact validation

With eleven categories the subset space is `2^11 = 2048`, so every TMEB and
EMTT instance can be solved by complete enumeration. That enumeration is the
ground truth against which both the MILP and the greedy heuristics are checked.

| File | What it is |
|---|---|
| `qwen_tmeb_exact_vs_heuristic.csv` | One row per `(model, beta, budget)`: the brute-force optimum and its alternate optima, the MILP answer, whether the two agree, the heuristic answer, whether the constraint is satisfied, whether the selected set matches, the absolute gap, the approximation ratio, and the runtime of each of the three solvers. |
| `qwen_emtt_exact_vs_heuristic.csv` | The same, per `(model, beta, token target)`. |
| `test_optimizers_v1.py` | Self-tests of the optimiser implementations: formulation invariants, the `beta = 0` boundary rule, agreement of MILP with enumeration. |
| `optimizer_selftest_v1.json` | The recorded outcome of that self-test run. |

The enumeration itself is `brute_force_tmeb` / `brute_force_emtt` in
`../milp/optimizers_v1.py` (and the `_nominal` variants for a
cardinality-dependent `beta` in `../milp/optimizers_nominal_v1.py`). The driver
that produced the two CSVs is `../milp/stage16_17_optimize_v1.py`.

A heuristic that returns a *different* subset with the *same* objective value
is recorded as an alternate optimum, not as a failure.
