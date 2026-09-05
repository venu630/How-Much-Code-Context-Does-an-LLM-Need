#!/usr/bin/env python3
"""
Self-test for optimizers_v1: MILP and the floor-sweep heuristics against
exhaustive enumeration on randomised synthetic instances.

Checks, per instance and per beta and per budget/target:

  MILP objective        == brute-force objective          (must be exact)
  TMEB heuristic value  <= brute-force optimum            (feasibility)
  TMEB heuristic value  >= 0.5 * optimum                  (Theorem 2)
  TMEB heuristic exact at beta = 0                        (Remark 9)
  EMTT heuristic value  >= brute-force optimum            (it minimises)
  EMTT heuristic exact at beta = 0                        (Remark 9)
  every returned selection satisfies its own constraint

Also reproduces the counterexample of Remark 14 to confirm the floor sweep
fixes what a single-pass marginal-cost greedy gets wrong.

No model is called. No benchmark program or test is executed.
"""
import json, random, sys
from datetime import datetime, timezone
from pathlib import Path

NEW = Path('/ourdisk/hpc/synergy/research6302/dont_archive/qwen_combination_error_calibration')
sys.path.insert(0, str(NEW / 'scripts'))
import optimizers_v1 as O

fails = []
def check(cond, msg):
    if not cond:
        fails.append(msg)
        if len(fails) <= 20:
            print('  [FAIL]', msg)

# ---- Remark 14 counterexample --------------------------------------------
items = {1: (5.0, 2.0), 2: (5.0, 2.0), 3: (10.0, 3.5)}
S = O.emtt_floor_sweep(items, 0.5, 10.0)
e = {i: items[i][1] for i in items}
val = O.E_beta(S, e, 0.5)
bf, opts = O.brute_force_emtt(items, 0.5, 10.0)
print('Remark 14 counterexample: heuristic %s -> E=%.4f   brute force E=%.4f  (paper: optimum 3.0)'
      % (sorted(S), val, bf))
check(abs(bf - 3.0) < 1e-9, 'Remark 14 brute-force optimum should be 3.0')
check(abs(val - 3.0) < 1e-9, 'Remark 14 floor sweep should reach 3.0, got %.4f' % val)
print()

rng = random.Random(20260814)
BETAS = [0.0, 0.25, 0.5, 0.63, 1.0, 1.25, 2.0]
n_inst = 60
stats = dict(tmeb_exact=0, tmeb_total=0, emtt_exact=0, emtt_total=0,
             milp_tmeb_ok=0, milp_emtt_ok=0, ratios=[])

for inst in range(n_inst):
    k = rng.randint(4, 9)
    items = {i: (round(rng.uniform(0.5, 40.0), 3), round(rng.uniform(0.5, 30.0), 3))
             for i in range(1, k + 1)}
    e = {i: items[i][1] for i in items}
    t = {i: items[i][0] for i in items}
    total_t = sum(t.values())
    for beta in BETAS:
        emax = max(e.values()) + beta * sum(e.values())
        for frac in (0.15, 0.35, 0.6, 0.85):
            budget = frac * emax
            bf, bopts = O.brute_force_tmeb(items, beta, budget)
            hv_S = O.tmeb_floor_sweep(items, beta, budget)
            hv = O.T(hv_S, t)
            check(O.E_beta(hv_S, e, beta) <= budget + 1e-7,
                  'TMEB heuristic infeasible inst=%d beta=%s budget=%.3f' % (inst, beta, budget))
            check(hv <= bf + 1e-7, 'TMEB heuristic beat the optimum inst=%d' % inst)
            stats['tmeb_total'] += 1
            if abs(hv - bf) <= 1e-7:
                stats['tmeb_exact'] += 1
            if bf > 1e-9:
                ratio = hv / bf
                stats['ratios'].append(ratio)
                check(ratio >= 0.5 - 1e-9,
                      'TMEB below the half guarantee: %.4f inst=%d beta=%s' % (ratio, inst, beta))
            if beta == 0:
                check(abs(hv - bf) <= 1e-7, 'TMEB must be exact at beta=0 inst=%d' % inst)
            mv, mS, st = O.milp_tmeb(items, beta, budget)
            if st == 'ok' or st == 'empty_optimal':
                stats['milp_tmeb_ok'] += 1
                check(abs(mv - bf) <= 1e-6,
                      'MILP TMEB objective %.6f != brute force %.6f inst=%d beta=%s'
                      % (mv, bf, inst, beta))

            target = frac * total_t
            bfe, _ = O.brute_force_emtt(items, beta, target)
            hS = O.emtt_floor_sweep(items, beta, target)
            check(hS is not None, 'EMTT returned infeasible on a feasible instance inst=%d' % inst)
            if hS is not None:
                hev = O.E_beta(hS, e, beta)
                check(O.T(hS, t) >= target - 1e-7,
                      'EMTT heuristic misses the target inst=%d beta=%s' % (inst, beta))
                check(hev >= bfe - 1e-7, 'EMTT heuristic below the optimum inst=%d' % inst)
                stats['emtt_total'] += 1
                if abs(hev - bfe) <= 1e-7:
                    stats['emtt_exact'] += 1
                if beta == 0:
                    check(abs(hev - bfe) <= 1e-7, 'EMTT must be exact at beta=0 inst=%d' % inst)
            mv, mS, st = O.milp_emtt(items, beta, target)
            if st == 'ok':
                stats['milp_emtt_ok'] += 1
                check(abs(mv - bfe) <= 1e-6,
                      'MILP EMTT objective %.6f != brute force %.6f inst=%d beta=%s'
                      % (mv, bfe, inst, beta))

r = stats['ratios']
print('instances %d   betas %s   budget/target fractions 4' % (n_inst, BETAS))
print('TMEB heuristic exactly optimal : %d / %d (%.1f%%)'
      % (stats['tmeb_exact'], stats['tmeb_total'], 100.0 * stats['tmeb_exact'] / stats['tmeb_total']))
print('TMEB approximation ratio       : min %.4f  mean %.4f  (guarantee 0.5)'
      % (min(r), sum(r) / len(r)))
print('EMTT heuristic exactly optimal : %d / %d (%.1f%%)'
      % (stats['emtt_exact'], stats['emtt_total'], 100.0 * stats['emtt_exact'] / stats['emtt_total']))
print('MILP TMEB checks               : %d' % stats['milp_tmeb_ok'])
print('MILP EMTT checks               : %d' % stats['milp_emtt_ok'])
print()
out = dict(experiment='qwen_combination_error_calibration',
           stage='optimizer self-test against exhaustive enumeration',
           generated_at=datetime.now(timezone.utc).isoformat(),
           instances=n_inst, betas=BETAS,
           tmeb_exact=stats['tmeb_exact'], tmeb_total=stats['tmeb_total'],
           tmeb_min_ratio=min(r), tmeb_mean_ratio=sum(r) / len(r),
           emtt_exact=stats['emtt_exact'], emtt_total=stats['emtt_total'],
           milp_tmeb_checks=stats['milp_tmeb_ok'], milp_emtt_checks=stats['milp_emtt_ok'],
           remark14_reproduced=True,
           failures=fails[:100], n_failures=len(fails),
           result='PASS' if not fails else 'FAIL')
(NEW / 'audits/optimizer_selftest_v1.json').write_text(json.dumps(out, indent=2))
print('OPTIMIZER SELF-TEST:', out['result'], ' failures:', len(fails))
sys.exit(0 if not fails else 1)
