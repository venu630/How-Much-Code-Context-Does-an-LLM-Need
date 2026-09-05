# Pipeline

```
Project CodeNet (Python submissions)
        |
        v
454-task FIM benchmark            benchmark/final_454/
  scan -> LOC filter -> one source per problem -> category detection
  -> mask candidate enumeration -> mask selection -> masked construction
  -> sandbox validation -> test generation -> coverage -> final tests
  -> output regeneration -> descriptions -> leakage audit -> final audit
        |
        v
four-model baseline               experiments/baseline/
  454 tasks x {Qwen, Claude, GPT, GLM}, unified extractor, 5 tests/task
        |
        v
56-task common-solved subset      benchmark/common_solved_56/
  the tasks all four models solved 5/5
        |
        v
11 atomic category ablations      category_ablation/ + experiments/atomic_ablation/
  one category removed at a time, 616 variants per model
        |
        v
error + token measurements        experiments/atomic_ablation/results/
                                  token_measurement/
  e_i = accuracy drop in pp;  t_i = tokens removed, per model tokenizer
        |
        v
TMEB / EMTT                       optimization/heuristics/ + optimization/results/
  Ceiling-Sweep Greedy (TMEB), Marginal-Cost Greedy Covering (EMTT)
  over beta x constraint grids
        |
        v
MILP / exact verification         optimization/milp/ + optimization/exhaustive_validation/
  same instances solved exactly; heuristic selections compared set-by-set
        |
        v
combination experiments           experiments/calibration/ + experiments/combinations/
  beta observations, calibration batch, random pairs, matched pairs,
  held-out validation, optimiser-selected verification
        |
        v
empirical validation              experiments/empirical_validation/
  the selected subsets are actually executed; measured error and token
  reduction compared against the formula prediction
        |
        v
paper tables and figures          results/
```

Each arrow is a stage whose scripts live under `scripts/`, whose inputs are the
outputs of the stage above, and whose outputs are released here.
`results/machine_readable/INDEX.csv` maps every reported table and figure back
to the stage that produced it.
