# Optimisation

Two constrained selection problems over the eleven context categories, under
the anchored error model

    E_beta(S) = (1 - beta) * max_{i in S} e_i  +  beta * sum_{i in S} e_i,     E_beta({}) = 0

* **TMEB** — maximise token reduction subject to `E_beta(S) <= E`.
* **EMTT** — minimise `E_beta(S)` subject to token reduction `>= T_target`.

Both are NP-hard, so each instance is solved three ways and the answers
compared.

| Directory | Contents |
|---|---|
| `heuristics/` | The two greedy heuristics as run for the paper: Ceiling-Sweep Greedy (TMEB) and Marginal-Cost Greedy Covering (EMTT). One script per model; each writes that model's result CSVs into `results/<model>/`. |
| `milp/` | Exact mixed-integer formulations. `optimizers_v1.py` provides `milp_tmeb` / `milp_emtt` (assignment-variable formulation, scipy/HiGHS) together with `brute_force_tmeb` / `brute_force_emtt` and the floor-sweep heuristics, so that all three solve the identical instance. `optimizers_nominal_v1.py` adds the cardinality decomposition needed when `beta` depends on `|S|`. `stage16_17_optimize_v1.py` is the driver that produces the exact-versus-heuristic ground truth. `benchmark_runtime.py` times MILP against the heuristics on the four real instances and on a synthetic `k = 11..120` sweep. |
| `exhaustive_validation/` | Exhaustive enumeration results and the optimiser self-tests: `test_optimizers_v1.py`, its recorded outcome `optimizer_selftest_v1.json`, and the `qwen_{tmeb,emtt}_exact_vs_heuristic.csv` tables comparing brute force, MILP and heuristic on every instance. |
| `tmeb/`, `emtt/` | Per-problem pointers into the shared implementation and the per-model result files. |
| `results/` | Instance data (`<model>_strategy_inputs.csv`), the full `5 x 5` heuristic run tables, the selection / token / error matrices, the Qwen narrative summary, the surrogate-based budgets and targets, and the runtime measurements. |

The heuristic, exact-MILP and exhaustive code paths are kept separate on
purpose. Where one file provides more than one of them — `optimizers_v1.py`
does — the functions are named for which they are, and the directory READMEs
say which function belongs to which method.
