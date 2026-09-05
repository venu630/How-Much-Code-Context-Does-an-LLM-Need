#!/usr/bin/env python3
"""
STAGES 14 and 15 -- derive TMEB error budgets and EMTT token targets from the
measured Pareto structure.  PROPOSAL ONLY.  No Qwen execution.

WHY NOT 5/10/15/20/25.  Section 14 forbids reusing that grid unless the frontier
supports it.  The nominal frontier spans 0 to 86.07 pp with error quantiles
P10 12.44, P50 43.58, P90 75.14, so a 5-25 pp grid would sit entirely inside the
lower third and leave the upper two thirds of the frontier untested.

METHOD -- REGIME MIDPOINTS, not round numbers.
  1. Solve the exact problem on a dense candidate grid built from every distinct
     frontier value plus midpoints between consecutive ones.
  2. Group the grid by the OPTIMAL SUBSET it produces.  Each distinct optimum is
     a regime, and a regime occupies a closed interval of budgets/targets.
  3. Represent each regime by the MIDPOINT of its interval.  A midpoint is the
     most robust representative available: it is the budget furthest from the
     two thresholds at which the optimal decision flips, so a small surrogate
     error is least likely to change the answer.  Round numbers have no such
     property and can sit arbitrarily close to a flip.
  4. Discard regimes in which the constraint is not doing real work. v1 chose a
     TMEB budget with only 2 feasible subsets (admits almost nothing, so the
     optimum is forced) and an EMTT target satisfied by 2008 of 2047 subsets
     (admits almost everything, so it barely binds). Sections 14 and 15 forbid
     both. v2 keeps only regimes whose feasible set lies between MIN_FEAS_FRAC
     and MAX_FEAS_FRAC of the 2048 subsets.
  5. Choose five surviving regimes spread as evenly as possible.

This guarantees five DISTINCT optima, none trivial, none clustered.

Exact optimisation is by exhaustive enumeration over all 2048 subsets, which
Remark 11 of the theory note certifies as exact at k = 11.
"""
import csv, json
from datetime import datetime, timezone
from pathlib import Path
import numpy as np

NEW = Path('/ourdisk/hpc/synergy/research6302/dont_archive/qwen_combination_error_calibration')
BASELINE = 54924
RES = 100 / 56.0
N_PICK = 5
MIN_FEAS_FRAC = 0.02      # the constraint must exclude something real
MAX_FEAS_FRAC = 0.90      # the constraint must still bind

rows = [r for r in csv.DictReader((NEW / 'pareto/qwen_all_predicted_subsets.csv').open())
        if r['model'] == 'nominal_beta_hat']
sid = np.array([r['subset_id'] for r in rows])
cats = np.array([r['categories'] for r in rows])
card = np.array([int(r['cardinality']) for r in rows])
T = np.array([int(r['T_pred_tokens']) for r in rows], float)
Tp = np.array([float(r['T_pred_percent']) for r in rows])
E = np.array([float(r['E_hat_pp']) for r in rows])
front = np.array([r['on_pareto_frontier'] == 'True' for r in rows])

def tmeb(B):
    ok = E <= B + 1e-9
    if not ok.any():
        return 0.0, [], 0
    best = T[ok].max()
    win = np.where(ok & (np.abs(T - best) <= 1e-9))[0]
    return best, list(win), int(ok.sum())

def emtt(tau):
    ok = T >= tau - 1e-9
    if not ok.any():
        return None, [], 0
    best = E[ok].min()
    win = np.where(ok & (np.abs(E - best) <= 1e-9))[0]
    return best, list(win), int(ok.sum())

def regimes(values, solve, key):
    grid = sorted(set(list(values) + [(x + y) / 2 for x, y in zip(sorted(values), sorted(values)[1:])]))
    seen, order = {}, []
    for g in grid:
        obj, win, nfeas = solve(g)
        k = key(obj, win)
        if k not in seen:
            seen[k] = dict(lo=g, hi=g, obj=obj, winners=win, n_feasible=nfeas); order.append(k)
        else:
            seen[k]['hi'] = g
            seen[k]['n_feasible'] = nfeas
    return [seen[k] for k in order]

# ---------------- STAGE 14: TMEB budgets ------------------------------------
fe = sorted(set(E[front]))
reg = regimes(fe, tmeb, lambda o, w: round(o, 6))
reg = [g for g in reg if g['obj'] > 0 and g['obj'] < T.max() - 1e-9]
reg = [g for g in reg if MIN_FEAS_FRAC * 2048 <= g['n_feasible'] <= MAX_FEAS_FRAC * 2048]
tok = np.array([g['obj'] for g in reg])
picks = [int(np.argmin(np.abs(tok - q))) for q in np.linspace(tok.min(), tok.max(), N_PICK)]
picks = sorted(set(picks))
while len(picks) < N_PICK:
    cand = [i for i in range(len(reg)) if i not in picks]
    picks = sorted(picks + [cand[len(cand) // 2]])
budgets = []
for i in picks[:N_PICK]:
    g = reg[i]
    B = (g['lo'] + g['hi']) / 2.0
    obj, win, nfeas = tmeb(B)
    budgets.append(dict(budget_pp=round(B, 6), budget_tasks=round(B / RES, 4),
                        regime_lo_pp=round(g['lo'], 6), regime_hi_pp=round(g['hi'], 6),
                        regime_width_pp=round(g['hi'] - g['lo'], 6),
                        n_feasible_subsets=nfeas,
                        optimum_tokens=int(obj), optimum_token_percent=round(100 * obj / BASELINE, 6),
                        n_alternate_optima=len(win),
                        optimal_subsets='|'.join(sid[w] for w in win),
                        optimal_categories='|'.join(cats[w] for w in win),
                        optimal_cardinality='|'.join(str(card[w]) for w in win),
                        optimal_predicted_error_pp=round(float(E[win[0]]), 6),
                        headroom_pp=round(B - float(E[win[0]]), 6)))

# ---------------- STAGE 15: EMTT targets ------------------------------------
ft = sorted(set(T[front]))
reg2 = regimes(ft, emtt, lambda o, w: round(o, 6) if o is not None else None)
reg2 = [g for g in reg2 if g['obj'] is not None and g['obj'] > 0]
reg2 = [g for g in reg2 if MIN_FEAS_FRAC * 2048 <= g['n_feasible'] <= MAX_FEAS_FRAC * 2048]
err = np.array([g['obj'] for g in reg2])
picks2 = [int(np.argmin(np.abs(err - q))) for q in np.linspace(err.min(), err.max(), N_PICK)]
picks2 = sorted(set(picks2))
while len(picks2) < N_PICK:
    cand = [i for i in range(len(reg2)) if i not in picks2]
    picks2 = sorted(picks2 + [cand[len(cand) // 2]])
targets = []
for i in picks2[:N_PICK]:
    g = reg2[i]
    tau = (g['lo'] + g['hi']) / 2.0
    obj, win, nfeas = emtt(tau)
    targets.append(dict(target_tokens=round(tau, 3), target_percent=round(100 * tau / BASELINE, 6),
                        regime_lo_tokens=round(g['lo'], 3), regime_hi_tokens=round(g['hi'], 3),
                        regime_width_tokens=round(g['hi'] - g['lo'], 3),
                        n_feasible_subsets=nfeas,
                        optimum_error_pp=round(float(obj), 6), optimum_error_tasks=round(float(obj) / RES, 4),
                        n_alternate_optima=len(win),
                        optimal_subsets='|'.join(sid[w] for w in win),
                        optimal_categories='|'.join(cats[w] for w in win),
                        optimal_cardinality='|'.join(str(card[w]) for w in win),
                        optimal_token_percent=round(float(Tp[win[0]]), 6),
                        overshoot_tokens=int(T[win[0]] - tau)))

with (NEW / 'optimization/qwen_tmeb_budgets.csv').open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(budgets[0].keys())); w.writeheader(); w.writerows(budgets)
with (NEW / 'optimization/qwen_emtt_targets.csv').open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(targets[0].keys())); w.writeheader(); w.writerows(targets)
(NEW / 'optimization/qwen_budgets_targets_metadata.json').write_text(json.dumps(dict(
    experiment='qwen_combination_error_calibration', stage='STAGES 14-15 PROPOSAL',
    generated_at=datetime.now(timezone.utc).isoformat(), status='PROPOSED - NOT APPROVED',
    method='regime midpoints on the exactly-solved nominal frontier',
    rationale='a midpoint is the representative furthest from the thresholds where the optimal '
              'decision flips, so it is the most robust choice under surrogate error',
    excluded='trivial empty and whole-catalogue optima, plus any regime whose feasible set falls outside the feasibility window',
    feasibility_window=[MIN_FEAS_FRAC, MAX_FEAS_FRAC],
    n_tmeb_regimes_available=len(reg), n_emtt_regimes_available=len(reg2),
    budgets=budgets, targets=targets, qwen_executed=False), indent=2, default=float))

print('TMEB regimes available (non-trivial): %d   EMTT regimes available: %d' % (len(reg), len(reg2)))
print()
print('STAGE 14 -- PROPOSED TMEB ERROR BUDGETS')
h = '%-10s %-9s %8s %10s %10s %-34s %-4s %8s'
print(h % ('budget(pp)', 'in tasks', 'feasible', 'opt tokens', 'opt T%', 'optimal subset', '|S|', 'headroom'))
print('-' * 104)
for b in budgets:
    print(h % ('%.4f' % b['budget_pp'], '%.2f' % b['budget_tasks'], b['n_feasible_subsets'],
               b['optimum_tokens'], '%.3f%%' % b['optimum_token_percent'],
               '%s %s' % (b['optimal_subsets'], b['optimal_categories']),
               b['optimal_cardinality'], '%.3f' % b['headroom_pp']))
print()
print('STAGE 15 -- PROPOSED EMTT TOKEN TARGETS')
h2 = '%-12s %-9s %8s %10s %9s %-34s %-4s %9s'
print(h2 % ('target(tok)', 'target %', 'feasible', 'opt E(pp)', 'in tasks', 'optimal subset', '|S|', 'overshoot'))
print('-' * 108)
for t in targets:
    print(h2 % ('%.1f' % t['target_tokens'], '%.3f%%' % t['target_percent'], t['n_feasible_subsets'],
                '%.4f' % t['optimum_error_pp'], '%.2f' % t['optimum_error_tasks'],
                '%s %s' % (t['optimal_subsets'], t['optimal_categories']),
                t['optimal_cardinality'], t['overshoot_tokens']))
print()
print('distinct TMEB optima: %d of %d   distinct EMTT optima: %d of %d'
      % (len(set(b['optimal_subsets'] for b in budgets)), len(budgets),
         len(set(t['optimal_subsets'] for t in targets)), len(targets)))
print('PROPOSAL ONLY -- nothing solved for the record, nothing executed')
