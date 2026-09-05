#!/usr/bin/env python3
"""
STAGE 16 -- exact optimisation ground truth (brute force vs MILP)
STAGE 17 -- heuristic validation against that ground truth

All solvers use the SAME surrogate. Two families are run:

  NOMINAL      the frozen cardinality-dependent beta(r) = a + b(|S|-2).
               Brute force is exact and model agnostic. The MILP uses the
               cardinality decomposition of optimizers_nominal_v1: eleven
               published-form MILPs, one per |S|, each with a constant slice
               beta. The heuristic sweeps Algorithm 1 or 2 over the same slice
               constants and re-scores every candidate under the nominal model.

  CONSTANT     the sensitivity values, where the published MILP and the two
               floor-sweep algorithms apply verbatim and their guarantees hold.

Approximation ratios are reported only where the denominator is non-zero;
otherwise the absolute objective gap is the primary metric, as section 17
requires. A heuristic that returns a different subset with the same objective is
recorded as an ALTERNATE OPTIMUM, not as a failure.

No Qwen execution.
"""
import csv, json, time
from datetime import datetime, timezone
from pathlib import Path
import sys

NEW = Path('/ourdisk/hpc/synergy/research6302/dont_archive/qwen_combination_error_calibration')
sys.path.insert(0, str(NEW / 'scripts'))
import optimizers_v1 as O
import optimizers_nominal_v1 as ON

BASELINE = 54924
RES = 100 / 56.0

frozen = json.loads((NEW / 'surrogate/qwen_surrogate_parameters.json').read_text())
a = frozen['learned_parameters']['a']; b = frozen['learned_parameters']['b']
bs75 = frozen['SENSITIVITY_BETA']['conservative_for_budgeted_use']['beta_safe_Q75']
bs90 = frozen['SENSITIVITY_BETA']['conservative_for_budgeted_use']['beta_safe_Q90']

atomic = json.loads((NEW / 'atomic/qwen_atomic_metrics.json').read_text())
tok = {int(r['category_number']): int(r['t_i_corrected']) for r in csv.DictReader(
    (NEW / 'atomic/qwen_atomic_metrics_token_corrected_v2.csv').open())}
items = {r['category_number']: (float(tok[r['category_number']]), float(r['error_pp'])) for r in atomic}
NAME = {r['category_number']: r['category_name'] for r in atomic}
e = {i: items[i][1] for i in items}
t = {i: items[i][0] for i in items}
fmt = lambda S: '+'.join('%02d' % c for c in sorted(S)) if S else '(empty)'

budgets = [float(r['budget_pp']) for r in csv.DictReader((NEW / 'optimization/qwen_tmeb_budgets.csv').open())]
targets = [float(r['target_tokens']) for r in csv.DictReader((NEW / 'optimization/qwen_emtt_targets.csv').open())]
MODELS = [('nominal', None), ('beta_0.25', 0.25), ('beta_0.50', 0.50), ('beta_1.00', 1.00),
          ('beta_1.25', 1.25), ('beta_safe_Q75', bs75), ('beta_safe_Q90', bs90)]

tmeb_rows, emtt_rows = [], []
for mname, beta in MODELS:
    nominal = beta is None
    for B in budgets:
        s = time.perf_counter()
        if nominal: bf, opts = ON.brute_force_tmeb_nominal(items, a, b, B)
        else:       bf, opts = O.brute_force_tmeb(items, beta, B, cap=100.0)
        t_bf = time.perf_counter() - s
        s = time.perf_counter()
        if nominal: mv, mS = ON.milp_tmeb_nominal(items, a, b, B)
        else:
            mv, mS, _st = O.milp_tmeb(items, beta, B)
        t_ml = time.perf_counter() - s
        s = time.perf_counter()
        hS = ON.tmeb_heuristic_nominal(items, a, b, B) if nominal else O.tmeb_floor_sweep(items, beta, B)
        t_hu = time.perf_counter() - s
        hv = O.T(hS, t) if hS else 0.0
        hE = ON.E_nominal(hS, e, a, b) if nominal else O.E_beta(hS, e, beta, 100.0)
        gap = bf - hv
        tmeb_rows.append(dict(model=mname, beta=('cardinality-dependent' if nominal else beta),
            budget_pp=round(B, 6),
            brute_force_tokens=int(bf), brute_force_percent=round(100 * bf / BASELINE, 6),
            n_alternate_optima=len(opts), brute_force_subsets='|'.join(fmt(S) for S in opts),
            milp_tokens=int(mv), milp_subset=fmt(mS),
            milp_matches_brute_force=bool(abs(mv - bf) < 1e-6),
            milp_subset_is_an_exact_optimum=bool(mS is not None and any(mS == S for S in opts)),
            cap_active_at_optimum=bool(mS is not None and (
                (ON.E_nominal(mS, e, a, b, cap=None) if nominal
                 else O.E_beta(mS, e, beta, None)) > 100.0 + 1e-9)),
            heuristic_tokens=int(hv), heuristic_subset=fmt(hS),
            heuristic_error_pp=round(hE, 6), constraint_satisfied=bool(hE <= B + 1e-9),
            same_subset_as_exact=bool(any(hS == S for S in opts)),
            objective_optimal=bool(abs(gap) < 1e-6),
            alternate_optimum=bool(abs(gap) < 1e-6 and not any(hS == S for S in opts)),
            absolute_gap_tokens=int(gap), absolute_gap_percent=round(100 * gap / BASELINE, 6),
            approximation_ratio=(round(hv / bf, 6) if bf > 1e-9 else ''),
            runtime_brute_force_ms=round(1000 * t_bf, 3), runtime_milp_ms=round(1000 * t_ml, 3),
            runtime_heuristic_ms=round(1000 * t_hu, 3)))
    for tau in targets:
        s = time.perf_counter()
        if nominal: bf, opts = ON.brute_force_emtt_nominal(items, a, b, tau)
        else:       bf, opts = O.brute_force_emtt(items, beta, tau, cap=100.0)
        t_bf = time.perf_counter() - s
        s = time.perf_counter()
        if nominal: mv, mS = ON.milp_emtt_nominal(items, a, b, tau)
        else:
            mv, mS, _st = O.milp_emtt(items, beta, tau)
        t_ml = time.perf_counter() - s
        s = time.perf_counter()
        hS = ON.emtt_heuristic_nominal(items, a, b, tau) if nominal else O.emtt_floor_sweep(items, beta, tau)
        t_hu = time.perf_counter() - s
        hv = (ON.E_nominal(hS, e, a, b) if nominal else O.E_beta(hS, e, beta, 100.0)) if hS else None
        gap = (hv - bf) if hv is not None else None
        emtt_rows.append(dict(model=mname, beta=('cardinality-dependent' if nominal else beta),
            target_tokens=round(tau, 3), target_percent=round(100 * tau / BASELINE, 6),
            brute_force_error_pp=round(bf, 6), brute_force_error_tasks=round(bf / RES, 4),
            n_alternate_optima=len(opts), brute_force_subsets='|'.join(fmt(S) for S in opts),
            milp_error_pp_unbounded=round(mv, 6) if mv is not None else '',
            milp_error_pp_capped=(round(ON.E_nominal(mS, e, a, b) if nominal
                                        else O.E_beta(mS, e, beta, 100.0), 6) if mS else ''),
            milp_subset=fmt(mS) if mS else '',
            # The published MILP objective is the UNBOUNDED E_beta; brute force reports the
            # capped min(100, .) value the protocol uses. Comparing those two numbers directly
            # is meaningless wherever the cap is active. The meaningful checks are whether the
            # MILP selection attains the capped optimum and whether it is one of the exact optima.
            milp_matches_brute_force=bool(mS is not None and abs(
                (ON.E_nominal(mS, e, a, b) if nominal else O.E_beta(mS, e, beta, 100.0)) - bf) < 1e-6),
            milp_subset_is_an_exact_optimum=bool(mS is not None and any(mS == S for S in opts)),
            cap_active_at_optimum=bool(mS is not None and (
                (ON.E_nominal(mS, e, a, b, cap=None) if nominal
                 else O.E_beta(mS, e, beta, None)) > 100.0 + 1e-9)),
            heuristic_error_pp=round(hv, 6) if hv is not None else '',
            heuristic_subset=fmt(hS) if hS else '',
            heuristic_tokens=int(O.T(hS, t)) if hS else '',
            target_satisfied=bool(hS is not None and O.T(hS, t) >= tau - 1e-9),
            same_subset_as_exact=bool(hS is not None and any(hS == S for S in opts)),
            objective_optimal=bool(gap is not None and abs(gap) < 1e-6),
            alternate_optimum=bool(gap is not None and abs(gap) < 1e-6 and not any(hS == S for S in opts)),
            absolute_gap_pp=round(gap, 6) if gap is not None else '',
            absolute_gap_tasks=round(gap / RES, 4) if gap is not None else '',
            approximation_ratio=(round(hv / bf, 6) if (hv is not None and bf > 1e-9) else ''),
            runtime_brute_force_ms=round(1000 * t_bf, 3), runtime_milp_ms=round(1000 * t_ml, 3),
            runtime_heuristic_ms=round(1000 * t_hu, 3)))

with (NEW / 'optimization/qwen_tmeb_exact_vs_heuristic.csv').open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(tmeb_rows[0].keys())); w.writeheader(); w.writerows(tmeb_rows)
with (NEW / 'optimization/qwen_emtt_exact_vs_heuristic.csv').open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(emtt_rows[0].keys())); w.writeheader(); w.writerows(emtt_rows)

mism_t = [r for r in tmeb_rows if not r['milp_matches_brute_force']]
mism_e = [r for r in emtt_rows if not r['milp_matches_brute_force']]
(NEW / 'optimization/qwen_stage16_17_metadata.json').write_text(json.dumps(dict(
    experiment='qwen_combination_error_calibration', stage='STAGES 16-17',
    generated_at=datetime.now(timezone.utc).isoformat(),
    nominal=dict(a=a, b=b, note='cardinality-dependent beta; MILP by cardinality decomposition'),
    sensitivity=[x for _, x in MODELS if x is not None],
    budgets=budgets, targets=targets,
    milp_brute_force_disagreements=dict(tmeb=len(mism_t), emtt=len(mism_e)),
    qwen_executed=False), indent=2, default=float))

print('STAGE 16 -- EXACT AGREEMENT (MILP vs brute force)')
print('  TMEB rows %d, disagreements %d' % (len(tmeb_rows), len(mism_t)))
print('  EMTT rows %d, disagreements %d' % (len(emtt_rows), len(mism_e)))
for r in mism_t + mism_e:
    print('  MISMATCH', r)
print()
print('STAGE 17 -- NOMINAL MODEL, TMEB')
h = '%-11s %9s %11s %11s %8s %-28s %-28s'
print(h % ('budget', 'exact tok', 'heur tok', 'gap', 'ratio', 'exact subset', 'heuristic subset'))
print('-' * 112)
for r in [x for x in tmeb_rows if x['model'] == 'nominal']:
    print(h % ('%.4f' % r['budget_pp'], r['brute_force_tokens'], r['heuristic_tokens'],
               r['absolute_gap_tokens'], r['approximation_ratio'],
               r['brute_force_subsets'], r['heuristic_subset']))
print()
print('STAGE 17 -- NOMINAL MODEL, EMTT')
h2 = '%-12s %11s %11s %10s %8s %-28s %-28s'
print(h2 % ('target', 'exact E', 'heur E', 'gap(pp)', 'ratio', 'exact subset', 'heuristic subset'))
print('-' * 116)
for r in [x for x in emtt_rows if x['model'] == 'nominal']:
    print(h2 % ('%.0f' % r['target_tokens'], '%.4f' % r['brute_force_error_pp'],
                '%.4f' % r['heuristic_error_pp'], '%.4f' % r['absolute_gap_pp'],
                r['approximation_ratio'], r['brute_force_subsets'], r['heuristic_subset']))
print()
for lab, rowset, keyopt in (('TMEB', tmeb_rows, 'objective_optimal'), ('EMTT', emtt_rows, 'objective_optimal')):
    n = len(rowset); opt = sum(1 for r in rowset if r[keyopt])
    same = sum(1 for r in rowset if r['same_subset_as_exact'])
    alt = sum(1 for r in rowset if r['alternate_optimum'])
    con = sum(1 for r in rowset if r.get('constraint_satisfied', r.get('target_satisfied')))
    print('%s over ALL models: objective-optimal %d/%d | exact subset match %d/%d | alternate optima %d | constraint satisfied %d/%d'
          % (lab, opt, n, same, n, alt, con, n))
print()
import statistics as st
for lab, rowset in (('brute force', 'runtime_brute_force_ms'), ('MILP', 'runtime_milp_ms'), ('heuristic', 'runtime_heuristic_ms')):
    v = [r[rowset] for r in tmeb_rows + emtt_rows]
    print('runtime %-12s median %8.3f ms   max %9.3f ms' % (lab, st.median(v), max(v)))
