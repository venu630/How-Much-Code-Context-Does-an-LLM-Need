#!/usr/bin/env python3
"""
STAGE 13 -- evaluate the frozen surrogate on all 2048 subsets and extract the
exact Pareto frontier.  NO QWEN EXECUTION.

NOMINAL model: the frozen C_smooth,
    E_hat(S) = min(100, m_S + max(0, a + b(|S|-2)) d_S)
SENSITIVITY sweep, constant beta (NOT learned):
    0.25, 0.50, 1.00, 1.25 and the conservative beta_safe Q0.75 / Q0.90.

DOMINANCE. S1 dominates S2 iff T(S1) >= T(S2) and E_hat(S1) <= E_hat(S2) with at
least one strict.  The frontier is computed by exact pairwise comparison over
all 2048 subsets rather than by a sweep, so ties and alternate optima are
handled correctly and are reported rather than silently dropped.

TOKENS come from the corrected prompt-visible basis (54924), the basis on which
T_pred and every measured T_actual in this experiment are dimensionally
consistent.

CAP CHECK. The protocol applies min(100, .) everywhere, while Lemma 1 of the
theory note -- on which the floor-sweep heuristics depend -- is derived from the
UNBOUNDED form.  The two agree wherever the cap is inactive, so this script
reports exactly how many subsets and how many frontier points are clipped under
each beta, which is what licenses comparing heuristics against exact solvers in
Stages 16-17.
"""
import csv, json, math
from datetime import datetime, timezone
from pathlib import Path
import numpy as np

NEW = Path('/ourdisk/hpc/synergy/research6302/dont_archive/qwen_combination_error_calibration')
CAP = 100.0
BASELINE = 54924
RES = 100 / 56.0

frozen = json.loads((NEW / 'surrogate/qwen_surrogate_parameters.json').read_text())
a = frozen['learned_parameters']['a']; b = frozen['learned_parameters']['b']
bs75 = frozen['SENSITIVITY_BETA']['conservative_for_budgeted_use']['beta_safe_Q75']
bs90 = frozen['SENSITIVITY_BETA']['conservative_for_budgeted_use']['beta_safe_Q90']

feats = list(csv.DictReader((NEW / 'subset_space/qwen_all_subset_features_v2.csv').open()))
sid = [f['subset_id'] for f in feats]
m = np.array([float(f['m_S']) for f in feats])
d = np.array([float(f['d_S']) for f in feats])
r = np.array([int(f['cardinality']) for f in feats], float)
T = np.array([int(f['T_pred_tokens']) for f in feats], float)
Tp = np.array([float(f['T_pred_percent']) for f in feats])
empty = np.array([f['is_empty'] == 'True' for f in feats])

def E_nominal():
    beta = np.maximum(0.0, a + b * (r - 2))
    raw = m + beta * d
    raw[empty] = 0.0
    return np.minimum(CAP, raw), raw

def E_const(beta):
    raw = m + beta * d
    raw[empty] = 0.0
    return np.minimum(CAP, raw), raw

MODELS = [('nominal_beta_hat', None)] + [('beta_%s' % f'{x:g}', x) for x in (0.25, 0.50, 1.00, 1.25)] +          [('beta_safe_Q75_%.4f' % bs75, bs75), ('beta_safe_Q90_%.4f' % bs90, bs90)]

def frontier(Tv, Ev):
    n = len(Tv)
    order = np.lexsort((Ev, -Tv))
    nd = np.zeros(n, bool)
    best = math.inf
    for i in order:                       # a point is non-dominated iff no point with >= T has < E
        if Ev[i] < best - 1e-12:
            nd[i] = True; best = Ev[i]
        elif Ev[i] <= best + 1e-12:
            nd[i] = True                  # ties: equal E at equal-or-lower T -> alternate optimum
    # exact filter: drop any tie point that is strictly dominated
    keep = []
    idx = np.where(nd)[0]
    for i in idx:
        dominated = False
        for j in idx:
            if j == i: continue
            if Tv[j] >= Tv[i] - 1e-9 and Ev[j] <= Ev[i] + 1e-9 and                (Tv[j] > Tv[i] + 1e-9 or Ev[j] < Ev[i] - 1e-9):
                dominated = True; break
        if not dominated: keep.append(i)
    return np.array(sorted(keep, key=lambda i: (-Tv[i], Ev[i])))

rows = []
summary = []
front_rows = []
for name, beta in MODELS:
    E, raw = E_nominal() if beta is None else E_const(beta)
    clipped = int(np.sum(raw > CAP + 1e-12))
    f = frontier(T, E)
    fset = set(int(x) for x in f)
    for i in range(len(sid)):
        rows.append(dict(subset_id=sid[i], model=name,
                         categories=feats[i]['category_ids'], cardinality=int(r[i]),
                         m_S=round(float(m[i]), 6), d_S=round(float(d[i]), 6),
                         T_pred_tokens=int(T[i]), T_pred_percent=round(float(Tp[i]), 6),
                         E_hat_pp=round(float(E[i]), 6),
                         E_hat_unbounded_pp=round(float(raw[i]), 6),
                         cap_active=bool(raw[i] > CAP + 1e-12),
                         E_hat_tasks=round(float(E[i]) / RES, 4),
                         on_pareto_frontier=i in fset))
    for i in f:
        front_rows.append(dict(model=name, subset_id=sid[i],
                               categories=feats[i]['category_ids'], cardinality=int(r[i]),
                               T_pred_tokens=int(T[i]), T_pred_percent=round(float(Tp[i]), 6),
                               E_hat_pp=round(float(E[i]), 6),
                               E_hat_tasks=round(float(E[i]) / RES, 4),
                               cap_active=bool(raw[i] > CAP + 1e-12)))
    fe = E[f]; ft = Tp[f]
    summary.append(dict(model=name, beta=('cardinality-dependent' if beta is None else beta),
                        frontier_size=len(f), subsets_clipped=clipped,
                        frontier_points_clipped=int(np.sum(raw[f] > CAP + 1e-12)),
                        frontier_min_error_pp=float(fe.min()), frontier_max_error_pp=float(fe.max()),
                        frontier_min_token_percent=float(ft.min()),
                        frontier_max_token_percent=float(ft.max()),
                        max_tokens_at_error_le_10pp=float(np.max(Tp[E <= 10 + 1e-9])) if np.any(E <= 10 + 1e-9) else None,
                        max_tokens_at_error_le_25pp=float(np.max(Tp[E <= 25 + 1e-9])) if np.any(E <= 25 + 1e-9) else None,
                        max_tokens_at_error_le_50pp=float(np.max(Tp[E <= 50 + 1e-9])) if np.any(E <= 50 + 1e-9) else None))

with (NEW / 'pareto/qwen_all_predicted_subsets.csv').open('w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
with (NEW / 'pareto/qwen_pareto_frontier.csv').open('w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(front_rows[0].keys())); w.writeheader(); w.writerows(front_rows)
with (NEW / 'pareto/qwen_pareto_summary.csv').open('w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(summary[0].keys())); w.writeheader(); w.writerows(summary)
(NEW / 'pareto/qwen_pareto_metadata.json').write_text(json.dumps(dict(
    experiment='qwen_combination_error_calibration', stage='STAGE 13 -- surrogate enumeration and Pareto frontier',
    generated_at=datetime.now(timezone.utc).isoformat(),
    frozen_model_sha256=None, nominal=dict(a=a, b=b), sensitivity=[x for _, x in MODELS if x is not None],
    subsets=len(sid), token_basis='corrected prompt-visible, %d tokens' % BASELINE,
    dominance='T(S1) >= T(S2) and E_hat(S1) <= E_hat(S2), one strict; exact pairwise',
    qwen_executed=False, summary=summary), indent=2, default=float))

print('subsets evaluated per model : %d   models: %d' % (len(sid), len(MODELS)))
print()
h = '%-22s %-22s %9s %9s %9s %11s %11s' % ('model', 'beta', 'frontier', 'clipped', 'frontClip', 'minE(pp)', 'maxT(%)')
print(h); print('-' * len(h))
for s in summary:
    print('%-22s %-22s %9d %9d %9d %11.4f %11.4f' % (
        s['model'], str(s['beta']), s['frontier_size'], s['subsets_clipped'],
        s['frontier_points_clipped'], s['frontier_min_error_pp'], s['frontier_max_token_percent']))
print('-' * len(h))
print()
print('MAXIMUM ACHIEVABLE TOKEN REDUCTION AT A GIVEN PREDICTED ERROR CEILING')
print('%-22s %14s %14s %14s' % ('model', 'E<=10pp', 'E<=25pp', 'E<=50pp'))
for s in summary:
    f = lambda v: ('%.2f%%' % v) if v is not None else 'infeasible'
    print('%-22s %14s %14s %14s' % (s['model'], f(s['max_tokens_at_error_le_10pp']),
                                    f(s['max_tokens_at_error_le_25pp']), f(s['max_tokens_at_error_le_50pp'])))
print()
nom = [s for s in summary if s['model'] == 'nominal_beta_hat'][0]
print('NOMINAL frontier: %d non-dominated subsets of 2048; %d subsets clipped at 100 pp, '
      '%d of them on the frontier' % (nom['frontier_size'], nom['subsets_clipped'], nom['frontier_points_clipped']))
