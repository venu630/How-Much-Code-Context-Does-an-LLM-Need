# TMEB and EMTT Heuristics on the Qwen 11-Category Ablation

Spec: `token_optimization_final.pdf` (8 pp.) — error model Eq. (2), Algorithm 1
(Ceiling-Sweep Greedy for TMEB), Algorithm 2 (Marginal-Cost Greedy Covering for EMTT).
Executed on `oneai.ourcloud.ou.edu` (Python 3.12.3); results retrieved locally.

No Qwen generation, no new ablation, no β fitting, no MILP.

---

## Stage 1 — Recovered Qwen inputs

Model **Qwen3-Coder-Next Q8_0**, 56-task common-solved benchmark.
`e_i = 100(1 − correct/56)` pp; `t_i = baseline − ablated` tokens (native tokenizer).

**Baseline denominator: 54,976 tokens** (used for both `t_i` %, and for converting
EMTT % targets to token targets).

| Category | Name | e_i (pp) | t_i (tokens) | t_i % |
|---|---|---:|---:|---:|
| 01 | import_statements | 3.5714 | 1,004 | 1.8263 |
| 02 | global_declarations | 10.7143 | 3,418 | 6.2173 |
| 03 | function_class_signatures | 23.2143 | 4,568 | 8.3091 |
| 04 | conditional_headers | 26.7857 | 6,006 | 10.9248 |
| 05 | loop_headers | 23.2143 | 3,070 | 5.5843 |
| 06 | io_statements | 12.5000 | 1,455 | 2.6466 |
| 07 | return_control_transfer | 19.6429 | 3,826 | 6.9594 |
| 08 | assignment_expression_operations | 60.7143 | 15,624 | 28.4197 |
| 09 | comments | 1.7857 | 7,322 | 13.3185 |
| 10 | blank_lines | 5.3571 | 177 | 0.3220 |
| 11 | whitespace_formatting | 3.5714 | 2,020 | 3.6743 |

All 11 present. Σt_i = 48,490 tokens = 88.20 % of baseline (so every EMTT target ≤ 30 % is feasible).

**Provenance (three independent machine-generated sources, all agreeing):**
1. `files/final56_ablation_four_model_report.txt` — per-model correct/56 and Err% (rows 94–104), and Tok red% (rows 288–298).
2. `files/ablation_token_counts.tex` — `tab:token-main` (tokens removed) and `tab:token-ablated` (ablated totals); `54,976 − ablated = removed` reproduces exactly for all 11.
3. `files/ablation_error_vs_tokens_table.tex` and `files/atomic_and_pair_tables.tex` (`tab:ref-atomic`).

The per-task `dont_archive/ablation_dataset/` artifacts are not resident on `oneai`; the
above generated report/tables are the authoritative machine-readable outputs available, and
they cross-validate to the last digit. Inputs were frozen before Stage 3.

---

## Stage 2 — Error model

`E_β(S) = (1−β)·max_{i∈S} e_i + β·Σ_{i∈S} e_i`, with `E_β(∅) = 0`.
β ∈ {0, 0.4, 0.61, 0.8, 1.0}, used as given — nothing learned or modified.

---

## Stage 6 — TMEB results (25 runs)

Algorithm 1, budgets {5, 10, 20, 30, 60} pp. β = 0 uses the exact boundary rule
`{i : e_i ≤ E}`; β > 0 uses the ceiling sweep with the Remark 3 ½-approximate inner
pack (best of {greedy ratio fill, best single admissible item}).

| β | Budget (pp) | Selected categories | \|S\| | Token reduction | Token red. % | Predicted error | Feasible |
|---:|---:|---|---:|---:|---:|---:|---|
| 0 | 5 | 01+09+11 | 3 | 10,346 | 18.82 | 3.5714 | yes |
| 0 | 10 | 01+09+10+11 | 4 | 10,523 | 19.14 | 5.3571 | yes |
| 0 | 20 | 01+02+06+07+09+10+11 | 7 | 19,222 | 34.96 | 19.6429 | yes |
| 0 | 30 | 01+02+03+04+05+06+07+09+10+11 | 10 | 32,866 | 59.78 | 26.7857 | yes |
| 0 | 60 | 01+02+03+04+05+06+07+09+10+11 | 10 | 32,866 | 59.78 | 26.7857 | yes |
| 0.4 | 5 | 09+11 | 2 | 9,342 | 16.99 | 4.2857 | yes |
| 0.4 | 10 | 01+09+10+11 | 4 | 10,523 | 19.14 | 8.9286 | yes |
| 0.4 | 20 | 02+06+09+11 | 4 | 14,215 | 25.86 | 18.9286 | yes |
| 0.4 | 30 | 01+02+07+09+10+11 | 6 | 17,767 | 32.32 | 29.6429 | yes |
| 0.4 | 60 | 01+02+03+04+06+07+09+10+11 | 9 | 29,796 | 54.20 | 58.9286 | yes |
| 0.61 | 5 | 09+11 | 2 | 9,342 | 16.99 | 4.6607 | yes |
| 0.61 | 10 | 01+09+11 | 3 | 10,346 | 18.82 | 6.8393 | yes |
| 0.61 | 20 | 01+02+09+10+11 | 5 | 13,941 | 25.36 | 19.4286 | yes |
| 0.61 | 30 | 02+07+09+11 | 4 | 16,586 | 30.17 | 29.4464 | yes |
| 0.61 | 60 | 01+02+03+04+09+10+11 | 7 | 24,515 | 44.59 | 56.1964 | yes |
| 0.8 | 5 | 09+11 | 2 | 9,342 | 16.99 | 5.0000 | yes |
| 0.8 | 10 | 01+09+11 | 3 | 10,346 | 18.82 | 7.8571 | yes |
| 0.8 | 20 | 01+02+09+11 | 4 | 13,764 | 25.04 | 17.8571 | yes |
| 0.8 | 30 | 01+02+06+09+11 | 5 | 15,219 | 27.68 | 28.2143 | yes |
| 0.8 | 60 | 01+02+04+07+09+11 | 6 | 23,596 | 42.92 | 58.2143 | yes |
| 1 | 5 | 09 | 1 | 7,322 | 13.32 | 1.7857 | yes |
| 1 | 10 | 01+09+11 | 3 | 10,346 | 18.82 | 8.9286 | yes |
| 1 | 20 | 01+02+09+11 | 4 | 13,764 | 25.04 | 19.6429 | yes |
| 1 | 30 | 02+06+09+11 | 4 | 14,215 | 25.86 | 28.5714 | yes |
| 1 | 60 | 01+02+04+06+09+11 | 6 | 21,225 | 38.61 | 58.9286 | yes |

### TMEB 5×5 — selected set

| β \ Budget | 5 | 10 | 20 | 30 | 60 |
|---:|---|---|---|---|---|
| 0 | 01+09+11 | 01+09+10+11 | 01+02+06+07+09+10+11 | 01+02+03+04+05+06+07+09+10+11 | 01+02+03+04+05+06+07+09+10+11 |
| 0.4 | 09+11 | 01+09+10+11 | 02+06+09+11 | 01+02+07+09+10+11 | 01+02+03+04+06+07+09+10+11 |
| 0.61 | 09+11 | 01+09+11 | 01+02+09+10+11 | 02+07+09+11 | 01+02+03+04+09+10+11 |
| 0.8 | 09+11 | 01+09+11 | 01+02+09+11 | 01+02+06+09+11 | 01+02+04+07+09+11 |
| 1 | 09 | 01+09+11 | 01+02+09+11 | 02+06+09+11 | 01+02+04+06+09+11 |

### TMEB 5×5 — achieved token reduction %

| β \ Budget | 5 | 10 | 20 | 30 | 60 |
|---:|---:|---:|---:|---:|---:|
| 0 | 18.82 | 19.14 | 34.96 | 59.78 | 59.78 |
| 0.4 | 16.99 | 19.14 | 25.86 | 32.32 | 54.20 |
| 0.61 | 16.99 | 18.82 | 25.36 | 30.17 | 44.59 |
| 0.8 | 16.99 | 18.82 | 25.04 | 27.68 | 42.92 |
| 1 | 13.32 | 18.82 | 25.04 | 25.86 | 38.61 |

---

## Stage 7 — EMTT results (25 runs)

Algorithm 2, targets {2, 5, 10, 20, 30} % of 54,976 tokens. β = 0 uses the exact
boundary rule (sort by `e_i` ascending, accumulate `t_i` until the target is met);
β > 0 uses `Δ(i|m) = βe_i + (1−β)max(0, e_i−m)`, `g_i = min(t_i, T−τ)`,
select `argmin ρ_i = Δ_i/g_i`, then the Algorithm 2 cleanup pass.

| β | Target % | Target tokens | Selected categories | \|S\| | Achieved token red. % | Predicted error | Feasible |
|---:|---:|---:|---|---:|---:|---:|---|
| 0 | 2 | 1,099.52 | 09 | 1 | 13.32 | 1.7857 | yes |
| 0 | 5 | 2,748.80 | 09 | 1 | 13.32 | 1.7857 | yes |
| 0 | 10 | 5,497.60 | 09 | 1 | 13.32 | 1.7857 | yes |
| 0 | 20 | 10,995.20 | 01+02+09+10+11 | 5 | 25.36 | 10.7143 | yes |
| 0 | 30 | 16,492.80 | 01+02+06+07+09+10+11 | 7 | 34.96 | 19.6429 | yes |
| 0.4 | 2 | 1,099.52 | 09 | 1 | 13.32 | 1.7857 | yes |
| 0.4 | 5 | 2,748.80 | 09 | 1 | 13.32 | 1.7857 | yes |
| 0.4 | 10 | 5,497.60 | 09 | 1 | 13.32 | 1.7857 | yes |
| 0.4 | 20 | 10,995.20 | 02+09+11 | 3 | 23.21 | 12.8571 | yes |
| 0.4 | 30 | 16,492.80 | 02+07+09+11 | 4 | 30.17 | 26.0714 | yes |
| 0.61 | 2 | 1,099.52 | 09 | 1 | 13.32 | 1.7857 | yes |
| 0.61 | 5 | 2,748.80 | 09 | 1 | 13.32 | 1.7857 | yes |
| 0.61 | 10 | 5,497.60 | 09 | 1 | 13.32 | 1.7857 | yes |
| 0.61 | 20 | 10,995.20 | 02+09+11 | 3 | 23.21 | 13.9821 | yes |
| 0.61 | 30 | 16,492.80 | 02+07+09+11 | 4 | 30.17 | 29.4464 | yes |
| 0.8 | 2 | 1,099.52 | 09 | 1 | 13.32 | 1.7857 | yes |
| 0.8 | 5 | 2,748.80 | 09 | 1 | 13.32 | 1.7857 | yes |
| 0.8 | 10 | 5,497.60 | 09 | 1 | 13.32 | 1.7857 | yes |
| 0.8 | 20 | 10,995.20 | 02+09+11 | 3 | 23.21 | 15.0000 | yes |
| 0.8 | 30 | 16,492.80 | 02+07+09+11 | 4 | 30.17 | 32.5000 | yes |
| 1 | 2 | 1,099.52 | 09 | 1 | 13.32 | 1.7857 | yes |
| 1 | 5 | 2,748.80 | 09 | 1 | 13.32 | 1.7857 | yes |
| 1 | 10 | 5,497.60 | 09 | 1 | 13.32 | 1.7857 | yes |
| 1 | 20 | 10,995.20 | 02+09+11 | 3 | 23.21 | 16.0714 | yes |
| 1 | 30 | 16,492.80 | 02+07+09+11 | 4 | 30.17 | 35.7143 | yes |

### EMTT 5×5 — selected set

| β \ Target % | 2 | 5 | 10 | 20 | 30 |
|---:|---|---|---|---|---|
| 0 | 09 | 09 | 09 | 01+02+09+10+11 | 01+02+06+07+09+10+11 |
| 0.4 | 09 | 09 | 09 | 02+09+11 | 02+07+09+11 |
| 0.61 | 09 | 09 | 09 | 02+09+11 | 02+07+09+11 |
| 0.8 | 09 | 09 | 09 | 02+09+11 | 02+07+09+11 |
| 1 | 09 | 09 | 09 | 02+09+11 | 02+07+09+11 |

### EMTT 5×5 — predicted error (pp)

| β \ Target % | 2 | 5 | 10 | 20 | 30 |
|---:|---:|---:|---:|---:|---:|
| 0 | 1.7857 | 1.7857 | 1.7857 | 10.7143 | 19.6429 |
| 0.4 | 1.7857 | 1.7857 | 1.7857 | 12.8571 | 26.0714 |
| 0.61 | 1.7857 | 1.7857 | 1.7857 | 13.9821 | 29.4464 |
| 0.8 | 1.7857 | 1.7857 | 1.7857 | 15.0000 | 32.5000 |
| 1 | 1.7857 | 1.7857 | 1.7857 | 16.0714 | 35.7143 |

---

## Stage 5 — Validation

Every solution was re-verified by parsing the selected category IDs back out of the
written CSVs and recomputing `E_β(S)` and `T(S)` from the frozen input table — cached
algorithm values were not trusted.

- TMEB: 25/25 satisfy `E_β(S) ≤ E`. 0 violations, 0 error mismatches.
- EMTT: 25/25 satisfy `T(S) ≥ T_target`. 0 violations, 0 token mismatches.

Two additional consistency checks, both clean:
- TMEB token reduction is **monotone non-decreasing in the budget** along every β row.
- TMEB token reduction is **monotone non-increasing in β** down every budget column.
Neither is enforced by the algorithm, so both passing is independent evidence the
ceiling sweep and the β boundary rules are wired correctly.

---

## Stage 8 — β behaviour

### TMEB, β: 0 → 0.4 → 0.61 → 0.8 → 1

β controls how much a *secondary* strategy costs once the ceiling is set, so raising β
steadily shrinks the affordable set and the recoverable tokens.

- **β = 0 (optimistic).** Only the worst selected error counts, so secondaries are free
  and the rule degenerates to "take everything under the budget." This produces the
  largest sets and the largest savings by a wide margin — 10 of 11 categories at budgets
  30 and 60 pp, 59.78 % tokens. It also saturates early: budgets 30 and 60 give the same
  answer, because at 30 pp everything except assignment/expression (60.71 pp) is already
  admissible and there is nothing left to add.
- **β = 0.4.** Secondaries now cost 0.4 of their own error, and the budget starts binding.
  At 20 pp the set drops from 7 categories to 4 and savings fall 34.96 % → 25.86 %; at
  60 pp, 59.78 % → 54.20 %. The high-error, token-rich categories are the first to go.
- **β = 0.61 (empirically calibrated).** The deployed operating point. Sets contract
  further at the loose budgets — 44.59 % at 60 pp, roughly three-quarters of the
  optimistic figure — while the tight budgets (5, 10 pp) are almost unchanged, since at
  those budgets only two or three tiny-error categories fit under any β.
- **β = 0.8 and β = 1 (pessimistic/additive).** Errors stack nearly or exactly fully.
  The selections converge on the same cheap core — comments (09), whitespace (11),
  imports (01), globals (02) — plus whichever single mid-error category the remaining
  budget affords. At β = 1 and a 5 pp budget the model can afford exactly one strategy,
  comments alone, for 13.32 %.

The spread at a fixed budget is the interaction uncertainty the paper's bracketing is
meant to expose. It is small when the budget is tight (5 pp: 18.82 % → 13.32 %, a
5.5-point band) and large when it is loose (60 pp: 59.78 % → 38.61 %, a 21-point band):
the more strategies a budget lets you combine, the more the answer depends on how
strongly they interact.

A structural note: the ceiling sweep does exactly what Section 7.1 says it is for.
At β = 0.61 / 60 pp it deliberately admits conditional headers (04, 26.79 pp) and
signatures (03, 23.21 pp) as the ceiling, which a myopic ratio greedy would have
rejected on their own cost, and then fills cheap token-rich categories underneath.
Assignment/expression (08) — the single largest token win at 28.42 % — is never selected
at any β or budget: at 60.71 pp it exceeds every budget except 60 pp, and there it
consumes the ceiling so completely that nothing else fits underneath.

### EMTT, β: 0 → 0.4 → 0.61 → 0.8 → 1

EMTT is far more stable across β, and for a clear reason.

- **Targets 2, 5, 10 %** are all met by comments (09) alone: it removes 13.32 % of tokens
  at 1.7857 pp, the lowest atomic error in the set. Since `E_β(S) ≥ max_{i∈S} e_i` for
  every β (Proposition 1), no nonempty selection can score below 1.7857 pp, so `{09}` is
  not merely the greedy pick but provably optimal at all five β values. Predicted error is
  flat at 1.7857 pp across the entire top-left 5×3 block.
- **Targets 20 and 30 %** force a second and third strategy, and only here does β bite —
  and it changes the *error*, not the *selection*. For every β > 0 the chosen sets are
  identical (`02+09+11` at 20 %, `02+07+09+11` at 30 %); what varies is the predicted cost
  of that same set: 12.86 → 13.98 → 15.00 → 16.07 pp at the 20 % target, and 26.07 → 29.45
  → 32.50 → 35.71 pp at 30 %. This is the β-interpolation of Proposition 1 read directly
  off one fixed subset.
- **β = 0 selects differently.** Because secondaries are free, the optimistic rule has no
  incentive to keep the set small and simply sweeps up categories in ascending error until
  the target is met — 5 categories at the 20 % target and 7 at 30 %, versus 3 and 4 for
  β > 0. It reports the lowest error of any row (10.71 and 19.64 pp) precisely because it
  charges nothing for those extra members.

The practical reading: on this instance the *what to ablate* answer for EMTT is robust —
any β > 0 gives the same recommendation — while the *what it will cost you* answer spans
roughly 10 pp at the 30 % target. That is the quantity worth measuring directly.

β = 0.61 is the value calibrated in the source document from 11 singletons and 21 pairs.
β = 0.4 and β = 0.8 are intermediate sensitivity settings supplied for this run; they were
not learned or fitted here or anywhere.

---

## Stage 9 — Final audit

```text
Qwen strategies                       = 11
Beta values                           = 5
TMEB budgets                          = 5
TMEB heuristic instances              = 25
EMTT targets                          = 5
EMTT heuristic instances              = 25
Total heuristic optimization runs     = 50
Qwen generations performed            = 0
New ablation experiments performed    = 0
```

| Check | Result |
|---|---|
| No original file modified | pass — only new files created (`heuristic_optimization/`, and new CSVs in the previously empty `results/qwen/`) |
| No Qwen execution | pass — no model invoked; `e_i`, `t_i` read from stored artifacts |
| No MILP execution | pass — no solver imported or called |
| No β fitting | pass — the five β values are hard-coded constants |
| No missing result rows | pass — 25 TMEB + 25 EMTT = 50 |
| All TMEB outputs satisfy modeled budget | pass — 25/25, independently recomputed |
| All EMTT outputs satisfy modeled token target | pass — 25/25, independently recomputed |

## Files

| File | Contents |
|---|---|
| `qwen_strategy_inputs.csv` | Stage 1 frozen inputs (11 categories) |
| `qwen_tmeb_heuristic_results.csv` | 25 TMEB runs |
| `qwen_emtt_heuristic_results.csv` | 25 EMTT runs |
| `qwen_tmeb_selection_matrix.csv` | TMEB 5×5 selected sets |
| `qwen_tmeb_tokenpct_matrix.csv` | TMEB 5×5 achieved token reduction % |
| `qwen_emtt_selection_matrix.csv` | EMTT 5×5 selected sets |
| `qwen_emtt_error_matrix.csv` | EMTT 5×5 predicted error |
| `qwen_heuristic_summary.md` | This document |
| `run_heuristics.py` | Implementation (Algorithms 1 and 2) |

All seven CSVs are also written to `results/qwen/`.
Remote working copy: `oneai.ourcloud.ou.edu:~/paper_a_heuristics/`.
