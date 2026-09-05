#!/usr/bin/env python3
"""
STAGE 11 -- final out-of-sample validation of the FROZEN surrogate.

The six subsets scored here were reserved at Stage 4, never read during any
fit, and their predictions were computed and written to disk BEFORE execution.
This script only compares. It does not fit, tune, or select anything, and it
never writes to the frozen parameter file.

Reported per subset: predicted error, actual error, signed residual, absolute
error, error in failed-task units, floor-violation status, and whether the
prediction lands within 1, 2, 3 and 5 failed tasks.

Aggregate: MAE, RMSE, maximum absolute error, bias, under- and over-prediction
rate. Quantiles, where used, follow the single convention numpy.percentile
method='linear' (R type 7).

Sign convention: residual = prediction - actual. Negative means the surrogate
UNDER-predicts the error, which is the dangerous direction for a TMEB budget.
"""
import csv, hashlib, json, math
from datetime import datetime, timezone
from pathlib import Path
import numpy as np

NEW = Path('/ourdisk/hpc/synergy/research6302/dont_archive/qwen_combination_error_calibration')
RES = 100 / 56.0

frozen_path = NEW / 'surrogate/qwen_surrogate_parameters_pre_validation.json'
frozen = json.loads(frozen_path.read_text())
sha = hashlib.sha256(frozen_path.read_bytes()).hexdigest()
expected = (NEW / 'surrogate/qwen_surrogate_parameters_pre_validation.sha256').read_text().split()[0]
if sha != expected:
    raise SystemExit('FROZEN MODEL FILE CHANGED SINCE IT WAS FROZEN: %s != %s' % (sha, expected))
a, b = frozen['coefficients']['a'], frozen['coefficients']['b']

locked = {r['subset_id']: r for r in csv.DictReader(
    (NEW / 'validation/qwen_validation_frozen_predictions_v1.csv').open())}
actual = {r['subset_id']: r for r in csv.DictReader(
    (NEW / 'validation/qwen_validation_combination_results_v1.csv').open())}
calib = {r['subset_id'] for r in csv.DictReader(
    (NEW / 'calibration/qwen_calibration_combination_results_v2.csv').open())}
overlap = sorted(set(actual) & calib)
if overlap:
    raise SystemExit('VALIDATION SUBSETS APPEAR IN CALIBRATION: %s' % overlap)

rows = []
for sid in sorted(locked):
    L, A = locked[sid], actual[sid]
    pred = float(L['predicted_error_pp'])
    # recompute from the frozen coefficients as an independent check of the lock
    m, d, sz = float(A['m_S']), float(A['d_S']), int(A['size'])
    recomputed = min(100.0, m + max(0.0, a + b * (sz - 2)) * d)
    # The locked CSV stores predictions rounded to 6 decimals, so agreement can
    # only be asserted to half of the last stored digit. 5e-7 pp is 2.8e-7 of a
    # failed task; any real alteration of the frozen model would be orders of
    # magnitude larger, so this tolerance checks the lock without hiding tampering.
    LOCK_TOL = 5e-7
    if abs(recomputed - pred) > LOCK_TOL:
        raise SystemExit('%s: locked prediction %.9f does not match the frozen model %.9f '
                         '(difference %.3e exceeds the 6-decimal storage tolerance)'
                         % (sid, pred, recomputed, abs(recomputed - pred)))
    # residuals use the full-precision value implied by the frozen coefficients
    pred = recomputed
    act = float(A['E_actual_pp'])
    r = pred - act
    rows.append(dict(
        subset_id=sid, categories=A['categories'], size=sz,
        m_S=round(m, 6), d_S=round(d, 6), beta_r=round(max(0.0, a + b * (sz - 2)), 6),
        role=L['role'],
        correct_of_56=int(A['correct_of_56']),
        predicted_error_pp=round(pred, 6), actual_error_pp=round(act, 6),
        signed_residual_pp=round(r, 6), absolute_error_pp=round(abs(r), 6),
        signed_residual_tasks=round(r / RES, 4), absolute_error_tasks=round(abs(r) / RES, 4),
        direction=('under-predicted' if r < 0 else ('over-predicted' if r > 0 else 'exact')),
        floor_violation=(act < m - 1e-9),
        floor_difference_pp=round(act - m, 6),
        floor_difference_tasks=round((act - m) / RES, 4),
        within_1_task=bool(abs(r) <= 1 * RES + 1e-9),
        within_2_tasks=bool(abs(r) <= 2 * RES + 1e-9),
        within_3_tasks=bool(abs(r) <= 3 * RES + 1e-9),
        within_5_tasks=bool(abs(r) <= 5 * RES + 1e-9),
        T_pred_percent=float(L['T_pred_percent']),
        T_actual_percent=float(A['T_actual_percent']),
        delta_T_tokens=int(A['delta_T_tokens'])))

e = np.array([x['signed_residual_pp'] for x in rows])
agg = dict(
    n=len(rows),
    MAE=float(np.mean(np.abs(e))), RMSE=float(math.sqrt(np.mean(e ** 2))),
    max_abs=float(np.max(np.abs(e))), bias_mean_signed=float(np.mean(e)),
    MAE_tasks=float(np.mean(np.abs(e)) / RES), RMSE_tasks=float(math.sqrt(np.mean(e ** 2)) / RES),
    max_abs_tasks=float(np.max(np.abs(e)) / RES),
    underprediction_rate=float(np.mean(e < -1e-9)), overprediction_rate=float(np.mean(e > 1e-9)),
    within_1_task=float(np.mean([x['within_1_task'] for x in rows])),
    within_2_tasks=float(np.mean([x['within_2_tasks'] for x in rows])),
    within_3_tasks=float(np.mean([x['within_3_tasks'] for x in rows])),
    within_5_tasks=float(np.mean([x['within_5_tasks'] for x in rows])),
    floor_violations=int(sum(x['floor_violation'] for x in rows)))

out = NEW / 'surrogate/qwen_surrogate_validation.csv'
with out.open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
(NEW / 'validation/qwen_final_validation_results.csv').write_text(out.read_text())

meta = dict(experiment='qwen_combination_error_calibration',
            stage='STAGE 11 -- untouched final validation of the frozen surrogate',
            generated_at=datetime.now(timezone.utc).isoformat(),
            frozen_model=frozen['model_name'], frozen_equation=frozen['equation'],
            frozen_coefficients=frozen['coefficients'],
            frozen_file=str(frozen_path), frozen_sha256=sha,
            sha_verified_unchanged=True,
            predictions_locked_before_execution=True,
            refit_performed=False,
            calibration_LOO_MAE=frozen['leave_one_out']['MAE'],
            calibration_LOO_MAE_tasks=frozen['leave_one_out']['MAE_tasks'],
            per_subset=rows, aggregate=agg,
            quantile_convention=frozen['quantile_convention'],
            rule='these six were never used to tune a or b, change the model form, '
                 'choose coefficients, or select another surrogate')
(NEW / 'surrogate/qwen_stage11_validation_v1.json').write_text(json.dumps(meta, indent=2, default=float))

print('frozen model sha256 verified unchanged: %s' % sha)
print('locked predictions reproduce the frozen model exactly for all %d subsets' % len(rows))
print()
h = '%-7s %-3s %-30s %6s %10s %10s %10s %9s %9s %6s %6s %6s %6s %6s' % (
    'id', '|S|', 'categories', 'ok/56', 'pred', 'actual', 'resid', 'abs', 'tasks',
    'floor', '<=1', '<=2', '<=3', '<=5')
print(h); print('-' * len(h))
for x in rows:
    print('%-7s %-3d %-30s %3d/56 %10.4f %10.4f %+10.4f %9.4f %+9.2f %6s %6s %6s %6s %6s' % (
        x['subset_id'], x['size'], x['categories'], x['correct_of_56'],
        x['predicted_error_pp'], x['actual_error_pp'], x['signed_residual_pp'],
        x['absolute_error_pp'], x['signed_residual_tasks'],
        'VIOL' if x['floor_violation'] else '-',
        'Y' if x['within_1_task'] else '.', 'Y' if x['within_2_tasks'] else '.',
        'Y' if x['within_3_tasks'] else '.', 'Y' if x['within_5_tasks'] else '.'))
print('-' * len(h))
print()
print('AGGREGATE, TRULY UNSEEN (n=%d)' % agg['n'])
print('  MAE                  %8.4f pp  = %.2f failed tasks' % (agg['MAE'], agg['MAE_tasks']))
print('  RMSE                 %8.4f pp  = %.2f failed tasks' % (agg['RMSE'], agg['RMSE_tasks']))
print('  max absolute error   %8.4f pp  = %.2f failed tasks' % (agg['max_abs'], agg['max_abs_tasks']))
print('  bias (mean signed)   %+8.4f pp' % agg['bias_mean_signed'])
print('  underprediction rate %8.2f' % agg['underprediction_rate'])
print('  overprediction rate  %8.2f' % agg['overprediction_rate'])
print('  within 1 / 2 / 3 / 5 failed tasks: %.2f / %.2f / %.2f / %.2f'
      % (agg['within_1_task'], agg['within_2_tasks'], agg['within_3_tasks'], agg['within_5_tasks']))
print('  floor violations     %8d' % agg['floor_violations'])
print()
print('  calibration LOO MAE was %.4f pp (%.2f tasks) for comparison'
      % (meta['calibration_LOO_MAE'], meta['calibration_LOO_MAE_tasks']))
print()
print('results: %s' % out)
