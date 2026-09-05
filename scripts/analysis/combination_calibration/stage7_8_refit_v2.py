#!/usr/bin/env python3
"""
STAGES 7-8 REFIT -- all 26 calibration subsets, six candidate models.

LEAKAGE. The six reserved validation subsets are never read as fitting data.
The script asserts their absence and aborts if any appears.

QUANTILE CONVENTION. One convention is used for every quantile in every
artifact this script writes: numpy.percentile(..., method='linear'), the
standard linear interpolation between order statistics (R type 7). With n = 26
the median is the mean of the 13th and 14th order statistics, so it is unique
and reproducible. No other convention appears anywhere in the outputs.

BOUNDED PREDICTION, applied identically in fitting, CV and later optimisation:

    E_hat(S) = min(100, m_S + beta(.) d_S + [optional extra terms])

CANDIDATE MODELS
  A  global beta                       m + b0 d                          1
  B  coarse cardinality groups         m + b_g(r) d                      5
  C  smooth cardinality                m + (a + b(r-2)) d                2
  C+08   smooth + category-08 term     ... + g * 1[08 in S]              3
  C+tok  smooth + token reduction      ... + t * T_pred_percent          3
  C+08+tok  both, DIAGNOSTIC           ... + g * 1[08] + t * T_pred%     4

WHY C+tok EXISTS. The Stage 9 matched pairs that swap category 08 in or out
also differ in additive token reduction by 2285 and 2405 tokens (4.16 and 4.38
percentage points of the corrected baseline), whereas the two pairs that do not
touch 08 differ by only 43 and 114 tokens. In that design the 08 indicator and
the token mismatch are nearly perfectly aligned, so the measured 9-failed-task
gaps CANNOT distinguish a category-08 effect from a simple how-much-was-removed
effect. C+tok tests the second explanation on its own; C+08+tok tests whether
the 08 indicator still earns its parameter once token reduction is in the model.
Collinearity diagnostics are reported so the answer is interpretable rather
than merely numerical.

TOKEN PREDICTOR. T_pred_percent is the ADDITIVE prediction sum_i t_i on the
corrected 54924-token basis, not the measured reduction. Only the additive
quantity is available for all 2048 subsets without executing them, so only it
can appear in a deployable surrogate.

No model is called. No benchmark program or test is executed.
"""
import csv, json, math
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

NEW = Path('/ourdisk/hpc/synergy/research6302/dont_archive/qwen_combination_error_calibration')
N_TASKS = 56
RES = 100.0 / N_TASKS
CAP = 100.0
QMETHOD = 'linear'          # the single quantile convention, used everywhere


def q(a, p):
    return float(np.percentile(np.asarray(a, float), p, method=QMETHOD))


def metrics(y, p, n_params):
    e = p - y
    return dict(
        n_params=n_params,
        cv_MAE=round(float(np.mean(np.abs(e))), 6),
        cv_RMSE=round(float(math.sqrt(np.mean(e ** 2))), 6),
        cv_max_abs=round(float(np.max(np.abs(e))), 6),
        cv_bias_mean_signed=round(float(np.mean(e)), 6),
        cv_MAE_tasks=round(float(np.mean(np.abs(e)) / RES), 4),
        cv_RMSE_tasks=round(float(math.sqrt(np.mean(e ** 2)) / RES), 4),
        cv_max_abs_tasks=round(float(np.max(np.abs(e)) / RES), 4),
        underprediction_rate=round(float(np.mean(e < -1e-9)), 4),
        overprediction_rate=round(float(np.mean(e > 1e-9)), 4),
        within_1_task=round(float(np.mean(np.abs(e) <= RES + 1e-9)), 4),
        within_2_tasks=round(float(np.mean(np.abs(e) <= 2 * RES + 1e-9)), 4),
        within_3_tasks=round(float(np.mean(np.abs(e) <= 3 * RES + 1e-9)), 4))


rows = list(csv.DictReader((NEW / 'calibration/qwen_calibration_combination_results_v2.csv').open()))
reserved = {r['subset_id'] for r in csv.DictReader(
    (NEW / 'validation/proposals/qwen_final_validation_subsets.csv').open())}
leak = sorted({r['subset_id'] for r in rows} & reserved)
if leak:
    raise SystemExit('RESERVED VALIDATION SUBSETS PRESENT IN FITTING INPUT: %s' % leak)
print('calibration observations : %d' % len(rows))
print('reserved, never read     : %d  %s' % (len(reserved), sorted(reserved)))

feats = {r['subset_id']: r for r in csv.DictReader(
    (NEW / 'subset_space/qwen_all_subset_features_v2.csv').open())}

ids = [r['subset_id'] for r in rows]
m = np.array([float(r['m_S']) for r in rows])
d = np.array([float(r['d_S']) for r in rows])
y = np.array([float(r['E_actual_pp']) for r in rows])
rr = np.array([int(r['size']) for r in rows], float)
cats = [set(int(c) for c in r['categories'].split('+')) for r in rows]
h8 = np.array([1.0 if 8 in c else 0.0 for c in cats])
tp = np.array([float(feats[i]['T_pred_percent']) for i in ids])
beta_obs = np.array([float(r['beta_S']) for r in rows])
n = len(rows)

# ---------------- collinearity between the two competing explanations -------
def pearson(a, b):
    a = a - a.mean(); b = b - b.mean()
    return float(a @ b / math.sqrt((a @ a) * (b @ b)))

r_cal = pearson(h8, tp)
allf = [f for f in feats.values() if f['is_empty'] == 'False']
h8_all = np.array([1.0 if '08' in f['category_ids'].split('+') else 0.0 for f in allf])
tp_all = np.array([float(f['T_pred_percent']) for f in allf])
r_all = pearson(h8_all, tp_all)

def vif(X):
    out = []
    for j in range(X.shape[1]):
        others = np.delete(X, j, axis=1)
        A = np.column_stack([np.ones(len(X)), others])
        coef, *_ = np.linalg.lstsq(A, X[:, j], rcond=None)
        resid = X[:, j] - A @ coef
        ss_res = float(resid @ resid)
        xc = X[:, j] - X[:, j].mean()
        ss_tot = float(xc @ xc)
        r2 = 1 - ss_res / ss_tot if ss_tot > 0 else 0.0
        out.append(float('inf') if r2 >= 1 - 1e-12 else 1.0 / (1.0 - r2))
    return out

v_d, v_dr, v_h8, v_tp = vif(np.column_stack([d, d * (rr - 2), h8, tp]))
print()
print('COLLINEARITY between I[08 in S] and additive token reduction')
print('  Pearson r, the 26 calibration subsets : %+.4f' % r_cal)
print('  Pearson r, all 2047 nonempty subsets  : %+.4f' % r_all)
print('  VIF in the full design [d, d(r-2), 1[08], T%%] : d %.2f  d(r-2) %.2f  1[08] %.2f  T%% %.2f'
      % (v_d, v_dr, v_h8, v_tp))
print('  mean T_pred%% with 08 %.2f   without 08 %.2f   difference %.2f pp'
      % (tp[h8 == 1].mean(), tp[h8 == 0].mean(), tp[h8 == 1].mean() - tp[h8 == 0].mean()))

# ---------------- model definitions ------------------------------------------
GROUPS = [[2], [3], [4, 5], [6, 7, 8], [9, 10, 11]]

def fit_A(idx):
    dd, zz = d[idx], y[idx] - m[idx]
    return dict(kind='A', b0=max(0.0, float(dd @ zz / (dd @ dd))))

def fit_B(idx):
    betas = []
    for g in GROUPS:
        s = np.isin(rr[idx], g)
        if not s.any():
            betas.append(float('nan')); continue
        dd, zz = d[idx][s], (y[idx] - m[idx])[s]
        betas.append(max(0.0, float(dd @ zz / (dd @ dd))))
    med = float(np.nanmedian(betas))
    betas = [med if math.isnan(b) else b for b in betas]
    return dict(kind='B', betas=betas)

def _lin(idx, cols):
    A = np.column_stack([c[idx] for c in cols])
    z = y[idx] - m[idx]
    theta, *_ = np.linalg.lstsq(A, z, rcond=None)
    return [float(t) for t in theta]

def fit_C(idx):      return dict(kind='C',      th=_lin(idx, [d, d * (rr - 2)]))
def fit_C8(idx):     return dict(kind='C8',     th=_lin(idx, [d, d * (rr - 2), h8]))
def fit_CT(idx):     return dict(kind='CT',     th=_lin(idx, [d, d * (rr - 2), tp]))
def fit_C8T(idx):    return dict(kind='C8T',    th=_lin(idx, [d, d * (rr - 2), h8, tp]))

def predict(th, idx):
    k = th['kind']
    mm, dd, r_, hh, tt = m[idx], d[idx], rr[idx], h8[idx], tp[idx]
    if k == 'A':
        b = np.full(len(mm), th['b0'])
        return np.minimum(CAP, mm + b * dd)
    if k == 'B':
        b = np.array([th['betas'][next(i for i, g in enumerate(GROUPS) if int(x) in g)] for x in r_])
        return np.minimum(CAP, mm + b * dd)
    t = th['th']
    beta = np.maximum(0.0, t[0] + t[1] * (r_ - 2))
    out = mm + beta * dd
    if k == 'C8':  out = out + t[2] * hh
    if k == 'CT':  out = out + t[2] * tt
    if k == 'C8T': out = out + t[2] * hh + t[3] * tt
    return np.minimum(CAP, out)

MODELS = [('A_global', fit_A, 1), ('B_coarse', fit_B, 5), ('C_smooth', fit_C, 2),
          ('C_smooth+08', fit_C8, 3), ('C_smooth+token', fit_CT, 3),
          ('C_smooth+08+token', fit_C8T, 4)]

# identifiability guard for the 4-parameter diagnostic
A4 = np.column_stack([d, d * (rr - 2), h8, tp])
cond = float(np.linalg.cond(A4))
print('  condition number of the 4-column design : %.1f' % cond)
identifiable = cond < 1e6
if not identifiable:
    print('  -> C_smooth+08+token is NOT numerically identifiable; it will be skipped')
    MODELS = [x for x in MODELS if x[0] != 'C_smooth+08+token']

results, fitted, cvpreds = [], {}, {}
allidx = np.arange(n)
for name, fitter, npar in MODELS:
    fitted[name] = fitter(allidx)
    tr = predict(fitted[name], allidx)
    p = np.zeros(n)
    for i in range(n):
        keep = np.delete(allidx, i)
        p[i] = predict(fitter(keep), np.array([i]))[0]
    cvpreds[name] = p
    mt = metrics(y, p, npar)
    mt['model'] = name
    mt['train_MAE'] = round(float(np.mean(np.abs(tr - y))), 6)
    mt['train_RMSE'] = round(float(math.sqrt(np.mean((tr - y) ** 2))), 6)
    mt['cv_floor_violations'] = int(np.sum(p < m - 1e-9))
    mt['parameters'] = json.dumps(fitted[name])
    results.append(mt)

results.sort(key=lambda c: (c['cv_MAE'], c['n_params']))
out = NEW / 'surrogate/qwen_beta_model_comparison_v2.csv'
cols = ['model', 'n_params', 'train_MAE', 'train_RMSE', 'cv_MAE', 'cv_RMSE', 'cv_max_abs',
        'cv_bias_mean_signed', 'cv_MAE_tasks', 'cv_RMSE_tasks', 'cv_max_abs_tasks',
        'underprediction_rate', 'overprediction_rate', 'within_1_task', 'within_2_tasks',
        'within_3_tasks', 'cv_floor_violations', 'parameters']
with out.open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader()
    for r_ in results: w.writerow({k: r_[k] for k in cols})

print()
h = '%-19s %3s %9s %9s %9s %9s %9s %7s %7s %7s %7s' % (
    'model', 'np', 'cvMAE', 'cvRMSE', 'cvMAX', 'cvBias', 'MAEtask', 'under', 'over', '<=1tsk', '<=2tsk')
print(h); print('-' * len(h))
for r_ in results:
    print('%-19s %3d %9.4f %9.4f %9.4f %+9.4f %9.2f %7.2f %7.2f %7.2f %7.2f' % (
        r_['model'], r_['n_params'], r_['cv_MAE'], r_['cv_RMSE'], r_['cv_max_abs'],
        r_['cv_bias_mean_signed'], r_['cv_MAE_tasks'], r_['underprediction_rate'],
        r_['overprediction_rate'], r_['within_1_task'], r_['within_2_tasks']))
print('-' * len(h))

by = {r_['model']: r_ for r_ in results}
print()
print('DOES THE 08 TERM SURVIVE ONCE TOKEN REDUCTION IS IN THE MODEL?')
base = by['C_smooth']['cv_MAE']
print('  C_smooth                      %8.4f pp  (%.2f tasks)' % (base, base / RES))
for k in ('C_smooth+08', 'C_smooth+token', 'C_smooth+08+token'):
    if k in by:
        v = by[k]['cv_MAE']
        print('  %-28s %8.4f pp  (%.2f tasks)   vs C_smooth %+8.4f pp = %+.2f tasks'
              % (k, v, v / RES, v - base, (v - base) / RES))
if 'C_smooth+08+token' in by:
    inc = by['C_smooth+08+token']['cv_MAE'] - by['C_smooth+token']['cv_MAE']
    print('  incremental value of the 08 term ON TOP OF token reduction: %+8.4f pp = %+.2f tasks'
          % (inc, inc / RES))
    th = fitted['C_smooth+08+token']['th']
    print('  fitted gamma (08 term) with token in the model: %+.4f pp' % th[2])
    print('  fitted gamma (08 term) without token          : %+.4f pp' % fitted['C_smooth+08']['th'][2])

sb = np.sort(beta_obs)
diag = dict(experiment='qwen_combination_error_calibration',
            stage='STAGES 7-8 REFIT -- 26 calibration subsets, six candidates',
            generated_at=datetime.now(timezone.utc).isoformat(),
            quantile_convention='numpy.percentile method=%s (R type 7 linear interpolation)' % QMETHOD,
            n_observations=n, resolution_pp_per_task=RES,
            reserved_validation_never_read=sorted(reserved), leakage_check='passed',
            beta_S=dict(min=float(sb[0]), Q1=q(sb, 25), median=q(sb, 50), Q3=q(sb, 75),
                        max=float(sb[-1]), mean=float(np.mean(sb)),
                        beta_safe_Q75=q(sb, 75), beta_safe_Q90=q(sb, 90)),
            collinearity=dict(pearson_r_08_vs_token_calibration=round(r_cal, 6),
                              pearson_r_08_vs_token_all_2047=round(r_all, 6),
                              vif=dict(d=v_d, d_times_r_minus_2=v_dr, indicator_08=v_h8, token_percent=v_tp),
                              design_condition_number=cond,
                              four_parameter_model_identifiable=bool(identifiable),
                              mean_token_percent_with_08=float(tp[h8 == 1].mean()),
                              mean_token_percent_without_08=float(tp[h8 == 0].mean())),
            models=results, fitted_parameters=fitted,
            confound_note=('the Stage 9 matched 08-pairs differ in additive token reduction by 4.16 and '
                           '4.38 percentage points while the non-08 pairs differ by 0.08 and 0.21, so '
                           'those pairs alone cannot separate a category-08 effect from a token-volume '
                           'effect; the C_smooth+token and C_smooth+08+token comparisons above are the '
                           'test that can'),
            not_finalised=True)
(NEW / 'surrogate/qwen_refit_v2_diagnostics.json').write_text(json.dumps(diag, indent=2, default=float))

print()
print('beta_S over 26 observations, %s convention:' % QMETHOD)
print('  min %.4f  Q1 %.4f  median %.4f  Q3 %.4f  max %.4f  mean %.4f'
      % (sb[0], q(sb, 25), q(sb, 50), q(sb, 75), sb[-1], float(np.mean(sb))))
print('  beta_safe Q0.75 %.4f   Q0.90 %.4f' % (q(sb, 75), q(sb, 90)))
print()
print('comparison: %s' % out)
print('NOT FINALISED -- awaiting review. No validation subset read, materialised or executed.')
