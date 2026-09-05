#!/usr/bin/env python3
"""
STAGE 19 -- empirical verification of optimizer-selected subsets.

Two questions, kept separate.

  PREDICTION VALIDITY  does the frozen surrogate predict these subsets well?
                       predicted vs actual error, signed and absolute residual,
                       failed-task units, floor status.

  DECISION VALIDITY    does the chosen decision survive actual Qwen behaviour?
                       For a TMEB selection: is the MEASURED error still within
                       the budget it was selected under, and if not by how much?
                       For an EMTT selection: is the MEASURED token reduction
                       still at or above the target, and is the selection still
                       the best measured option among the subsets we measured?

A subset can be predicted badly yet remain a valid decision, and can be
predicted well yet lose to another measured subset. Both are reported.

Empirical domination uses ONLY measured quantities, over every subset measured
anywhere in this experiment, so it is a statement about evidence rather than
about the model.

No model is fitted here.
"""
import csv, json
from datetime import datetime, timezone
from pathlib import Path

NEW = Path('/ourdisk/hpc/synergy/research6302/dont_archive/qwen_combination_error_calibration')
RES = 100 / 56.0
BASELINE = 54924

meas = {}
for src, batch in (('calibration/qwen_calibration_combination_results_v2.csv', 'calibration'),
                   ('validation/qwen_validation_combination_results_v1.csv', 'validation'),
                   ('empirical_verification/qwen_empirical_verification_combination_results_v1.csv',
                    'empirical_verification')):
    p = NEW / src
    if not p.exists():
        continue
    for r in csv.DictReader(p.open()):
        meas[r['categories']] = dict(subset_id=r['subset_id'], batch=batch,
            E_actual=float(r['E_actual_pp']), correct=int(r['correct_of_56']),
            T_actual_pct=float(r['T_actual_percent']), T_actual_tok=int(r['T_actual_tokens']),
            T_pred_tok=int(r['T_pred_tokens']), m_S=float(r['m_S']), size=int(r['size']),
            floor_violation=r['floor_violation'] == 'True')

pred = {r['categories']: r for r in csv.DictReader(
    (NEW / 'pareto/qwen_all_predicted_subsets.csv').open()) if r['model'] == 'nominal_beta_hat'}
prop = list(csv.DictReader((NEW / 'empirical_verification/qwen_stage18_verification_proposal.csv').open()))

tmeb = list(csv.DictReader((NEW / 'optimization/qwen_tmeb_exact_vs_heuristic.csv').open()))
emtt = list(csv.DictReader((NEW / 'optimization/qwen_emtt_exact_vs_heuristic.csv').open()))
budget_of, target_of = {}, {}
for r in tmeb:
    if r['model'] != 'nominal': continue
    for c in r['brute_force_subsets'].split('|'): budget_of.setdefault(c, float(r['budget_pp']))
    if r['objective_optimal'] != 'True': budget_of.setdefault(r['heuristic_subset'], float(r['budget_pp']))
for r in emtt:
    if r['model'] != 'nominal': continue
    for c in r['brute_force_subsets'].split('|'): target_of.setdefault(c, float(r['target_tokens']))
    if r['objective_optimal'] != 'True' and r['heuristic_subset']:
        target_of.setdefault(r['heuristic_subset'], float(r['target_tokens']))

rows = []
for pr in prop:
    cats = pr['categories']
    if cats not in meas:
        continue
    M = meas[cats]; P = pred[cats]
    pe = float(P['E_hat_pp']); ae = M['E_actual']
    r = pe - ae
    dominators = [k for k, v in meas.items()
                  if k != cats and v['T_actual_tok'] >= M['T_actual_tok'] - 1e-9
                  and v['E_actual'] <= ae + 1e-9
                  and (v['T_actual_tok'] > M['T_actual_tok'] + 1e-9 or v['E_actual'] < ae - 1e-9)]
    B = budget_of.get(cats); T0 = target_of.get(cats)
    rows.append(dict(
        subset_id=M['subset_id'], categories=cats, cardinality=M['size'],
        priority=pr['priority'], selected_by=pr['selected_by'], measured_batch=M['batch'],
        correct_of_56=M['correct'],
        predicted_error_pp=round(pe, 6), actual_error_pp=round(ae, 6),
        signed_residual_pp=round(r, 6), absolute_residual_pp=round(abs(r), 6),
        signed_residual_tasks=round(r / RES, 4), absolute_residual_tasks=round(abs(r) / RES, 4),
        direction=('under-predicted' if r < 0 else 'over-predicted' if r > 0 else 'exact'),
        floor_violation=M['floor_violation'], floor_difference_pp=round(ae - M['m_S'], 6),
        predicted_token_tokens=M['T_pred_tok'],
        predicted_token_percent=round(100 * M['T_pred_tok'] / BASELINE, 6),
        actual_token_tokens=M['T_actual_tok'], actual_token_percent=round(M['T_actual_pct'], 6),
        token_residual_tokens=M['T_actual_tok'] - M['T_pred_tok'],
        tmeb_budget_pp=(round(B, 6) if B is not None else ''),
        tmeb_budget_satisfied_actual=(bool(ae <= B + 1e-9) if B is not None else ''),
        tmeb_violation_pp=(round(max(0.0, ae - B), 6) if B is not None else ''),
        tmeb_violation_tasks=(round(max(0.0, ae - B) / RES, 4) if B is not None else ''),
        emtt_target_tokens=(round(T0, 3) if T0 is not None else ''),
        emtt_target_satisfied_actual=(bool(M['T_actual_tok'] >= T0 - 1e-9) if T0 is not None else ''),
        emtt_shortfall_tokens=(int(max(0.0, T0 - M['T_actual_tok'])) if T0 is not None else ''),
        empirically_dominated=bool(dominators), n_dominators=len(dominators),
        dominated_by='|'.join(meas[k]['subset_id'] for k in dominators[:5])))

rows.sort(key=lambda x: (x['priority'], x['subset_id']))
out = NEW / 'empirical_verification/qwen_optimizer_empirical_validation.csv'
with out.open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

import math
e = [x['signed_residual_pp'] for x in rows]
tb = [x for x in rows if x['tmeb_budget_pp'] != '']
tg = [x for x in rows if x['emtt_target_tokens'] != '']
agg = dict(n=len(rows),
    MAE=sum(abs(v) for v in e) / len(e), RMSE=math.sqrt(sum(v * v for v in e) / len(e)),
    max_abs=max(abs(v) for v in e), bias=sum(e) / len(e),
    MAE_tasks=(sum(abs(v) for v in e) / len(e)) / RES,
    underprediction_rate=sum(1 for v in e if v < 0) / len(e),
    floor_violations=sum(1 for x in rows if x['floor_violation']),
    tmeb_checked=len(tb), tmeb_budget_satisfied=sum(1 for x in tb if x['tmeb_budget_satisfied_actual']),
    tmeb_max_violation_pp=max([x['tmeb_violation_pp'] for x in tb], default=0.0),
    emtt_checked=len(tg), emtt_target_satisfied=sum(1 for x in tg if x['emtt_target_satisfied_actual']),
    emtt_max_shortfall_tokens=max([x['emtt_shortfall_tokens'] for x in tg], default=0),
    empirically_dominated=sum(1 for x in rows if x['empirically_dominated']))
(NEW / 'empirical_verification/qwen_stage19_metadata.json').write_text(
    json.dumps(dict(experiment='qwen_combination_error_calibration', stage='STAGE 19',
                    generated_at=datetime.now(timezone.utc).isoformat(),
                    per_subset=rows, aggregate=agg, model_refitted=False), indent=2, default=float))

h = '%-3s %-7s %-30s %6s %9s %9s %9s %8s %-14s %-12s'
print('PREDICTION VALIDITY')
print(h % ('P', 'id', 'categories', 'ok/56', 'pred', 'actual', 'resid', 'tasks', 'direction', 'floor'))
print('-' * 118)
for x in rows:
    print(h % (x['priority'], x['subset_id'], x['categories'], '%d/56' % x['correct_of_56'],
               '%.4f' % x['predicted_error_pp'], '%.4f' % x['actual_error_pp'],
               '%+.4f' % x['signed_residual_pp'], '%+.2f' % x['signed_residual_tasks'],
               x['direction'], 'VIOLATION' if x['floor_violation'] else 'ok'))
print()
print('DECISION VALIDITY -- TMEB')
print('%-7s %-30s %10s %10s %-12s %10s' % ('id', 'categories', 'budget', 'actual E', 'satisfied', 'violation'))
print('-' * 86)
for x in tb:
    print('%-7s %-30s %10.4f %10.4f %-12s %10.4f' % (x['subset_id'], x['categories'],
          x['tmeb_budget_pp'], x['actual_error_pp'],
          'YES' if x['tmeb_budget_satisfied_actual'] else 'NO -- VIOLATED', x['tmeb_violation_pp']))
print()
print('DECISION VALIDITY -- EMTT')
print('%-7s %-30s %11s %11s %-12s %10s' % ('id', 'categories', 'target', 'actual tok', 'satisfied', 'shortfall'))
print('-' * 88)
for x in tg:
    print('%-7s %-30s %11.0f %11d %-12s %10s' % (x['subset_id'], x['categories'],
          x['emtt_target_tokens'], x['actual_token_tokens'],
          'YES' if x['emtt_target_satisfied_actual'] else 'NO -- MISSED', x['emtt_shortfall_tokens']))
print()
print('AGGREGATE (n=%d)' % agg['n'])
print('  MAE %.4f pp (%.2f tasks) | RMSE %.4f | max %.4f | bias %+.4f | under-pred rate %.2f'
      % (agg['MAE'], agg['MAE_tasks'], agg['RMSE'], agg['max_abs'], agg['bias'], agg['underprediction_rate']))
print('  floor violations %d' % agg['floor_violations'])
print('  TMEB budget satisfied under ACTUAL measurement: %d/%d (max violation %.4f pp = %.2f tasks)'
      % (agg['tmeb_budget_satisfied'], agg['tmeb_checked'], agg['tmeb_max_violation_pp'],
         agg['tmeb_max_violation_pp'] / RES))
print('  EMTT target satisfied under ACTUAL measurement: %d/%d (max shortfall %d tokens)'
      % (agg['emtt_target_satisfied'], agg['emtt_checked'], agg['emtt_max_shortfall_tokens']))
print('  empirically dominated by another measured subset: %d/%d' % (agg['empirically_dominated'], agg['n']))
print()
print('results: %s' % out)
