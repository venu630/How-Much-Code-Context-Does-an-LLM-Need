#!/usr/bin/env python3
"""
STAGE 18 -- propose empirical verification of optimizer outputs. PROPOSAL ONLY.

Collects every unique subset selected by
  * the exact TMEB optimum, at each approved budget
  * the exact EMTT optimum, at each approved target
  * the heuristic, wherever it disagreed with the exact optimum
across the nominal model and the six sensitivity models, deduplicates them, and
marks which are already measured among the 32 executed subsets.

Section 18 says to avoid executing a combination already measured during
calibration or validation, so already-measured selections are reported with
their MEASURED error rather than re-run.

SCOPE (v2). v1 included every exact optimum from all seven models and produced
27160 generations of proposed work. The cause: at the largest EMTT target the
beta >= 1 models are DEGENERATE -- their optimum is clipped at 100 pp, meaning
total failure, and 55 different subsets tie at that value. Verifying dozens of
subsets that the model itself predicts will fail every task is worthless.

v2 therefore proposes only what the NOMINAL frozen surrogate selects, since that
is the model whose decisions the experiment actually recommends. Selections that
arise only under a sensitivity beta are counted and reported, not executed: they
are robustness probes, not recommendations. Ties are also capped, because a
regime with many equally optimal subsets is telling us the constraint does not
discriminate, not that all of them merit measurement.

Priority for the ones that do need execution:
  P1  selected by the NOMINAL exact optimum -- these are the decisions the
      experiment actually recommends, so their empirical validity is the point
      of Stage 19
  P2  a heuristic choice that differs from the exact optimum -- measuring it
      shows whether the modelled gap is real
  P3  selected only under a sensitivity beta -- informative but not a decision
      the nominal model endorses

No Qwen execution.
"""
import csv, json
from datetime import datetime, timezone
from pathlib import Path

NEW = Path('/ourdisk/hpc/synergy/research6302/dont_archive/qwen_combination_error_calibration')
BASELINE = 54924
MAX_TIES = 3          # a regime with more ties than this does not discriminate; do not enumerate it
RES = 100 / 56.0

feats = {f['category_ids']: f for f in csv.DictReader(
    (NEW / 'subset_space/qwen_all_subset_features_v2.csv').open()) if f['is_empty'] == 'False'}
byid = {f['subset_id']: f for f in feats.values()}

measured = {}
for src, batch in (('calibration/qwen_calibration_combination_results_v2.csv', 'calibration'),
                   ('validation/qwen_validation_combination_results_v1.csv', 'validation')):
    for r in csv.DictReader((NEW / src).open()):
        measured[r['categories']] = dict(subset_id=r['subset_id'], batch=batch,
                                         actual_error_pp=float(r['E_actual_pp']),
                                         correct_of_56=int(r['correct_of_56']),
                                         T_actual_percent=float(r['T_actual_percent']))

pred = {}
for r in csv.DictReader((NEW / 'pareto/qwen_all_predicted_subsets.csv').open()):
    if r['model'] == 'nominal_beta_hat':
        pred[r['categories']] = r

sel = {}
def add(cats, role, model, detail, prio):
    if not cats or cats == '(empty)':
        return
    s = sel.setdefault(cats, dict(roles=set(), models=set(), details=[], priority=9))
    s['roles'].add(role); s['models'].add(model); s['details'].append(detail)
    s['priority'] = min(s['priority'], prio)

sens_only, skipped_ties = set(), []
for r in csv.DictReader((NEW / 'optimization/qwen_tmeb_exact_vs_heuristic.csv').open()):
    nom = r['model'] == 'nominal'
    ties = r['brute_force_subsets'].split('|')
    if len(ties) > MAX_TIES:
        skipped_ties.append(dict(problem='TMEB', model=r['model'], constraint=r['budget_pp'],
                                 n_ties=len(ties))); continue
    for c in ties:
        if nom: add(c, 'TMEB exact optimum', r['model'], 'budget %.4f pp' % float(r['budget_pp']), 1)
        else:   sens_only.add(c)
    if r['objective_optimal'] != 'True' and nom:
        add(r['heuristic_subset'], 'TMEB heuristic disagreement', r['model'],
            'budget %.4f pp, gap %s tokens' % (float(r['budget_pp']), r['absolute_gap_tokens']), 2)
for r in csv.DictReader((NEW / 'optimization/qwen_emtt_exact_vs_heuristic.csv').open()):
    nom = r['model'] == 'nominal'
    ties = r['brute_force_subsets'].split('|')
    if len(ties) > MAX_TIES:
        skipped_ties.append(dict(problem='EMTT', model=r['model'], constraint=r['target_tokens'],
                                 n_ties=len(ties))); continue
    for c in ties:
        if nom: add(c, 'EMTT exact optimum', r['model'], 'target %s tok' % r['target_tokens'], 1)
        else:   sens_only.add(c)
    if r['objective_optimal'] != 'True' and r['heuristic_subset'] and nom:
        add(r['heuristic_subset'], 'EMTT heuristic disagreement', r['model'],
            'target %s tok, gap %s pp' % (r['target_tokens'], r['absolute_gap_pp']), 2)
sens_only -= set(sel)

rows = []
for cats, s in sel.items():
    f = feats.get(cats)
    if f is None:
        continue
    p = pred[cats]
    m = measured.get(cats)
    rows.append(dict(
        subset_id=f['subset_id'], categories=cats, category_names=f['category_names'],
        cardinality=int(f['cardinality']),
        selected_by='; '.join(sorted(s['roles'])),
        selected_under_models='; '.join(sorted(s['models'])),
        priority=s['priority'],
        predicted_error_pp=round(float(p['E_hat_pp']), 6),
        predicted_error_tasks=round(float(p['E_hat_pp']) / RES, 4),
        predicted_token_percent=round(float(p['T_pred_percent']), 6),
        predicted_token_tokens=int(p['T_pred_tokens']),
        already_measured=bool(m), measured_batch=(m['batch'] if m else ''),
        measured_error_pp=(m['actual_error_pp'] if m else ''),
        measured_correct_of_56=(m['correct_of_56'] if m else ''),
        reason_to_execute=('already measured; reuse the existing measurement'
                           if m else '; '.join(s['details'][:3]))))
rows.sort(key=lambda r: (r['priority'], not r['already_measured'], r['subset_id']))

out = NEW / 'empirical_verification/qwen_stage18_verification_proposal.csv'
with out.open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

need = [r for r in rows if not r['already_measured']]
have = [r for r in rows if r['already_measured']]
p1 = [r for r in need if r['priority'] == 1]
p2 = [r for r in need if r['priority'] == 2]
p3 = [r for r in need if r['priority'] == 3]
(NEW / 'empirical_verification/qwen_stage18_metadata.json').write_text(json.dumps(dict(
    experiment='qwen_combination_error_calibration', stage='STAGE 18 PROPOSAL',
    generated_at=datetime.now(timezone.utc).isoformat(), status='PROPOSED - NOT APPROVED',
    scope='nominal frozen surrogate only; sensitivity-only selections counted, not executed',
    max_ties_enumerated=MAX_TIES, regimes_skipped_for_excessive_ties=skipped_ties,
    sensitivity_only_subsets_not_proposed=len(sens_only),
    unique_subsets=len(rows), already_measured=len(have), require_execution=len(need),
    by_priority=dict(P1=len(p1), P2=len(p2), P3=len(p3)),
    cost_all=len(need) * 56, cost_P1=len(p1) * 56, cost_P1_P2=(len(p1) + len(p2)) * 56,
    qwen_executed=False), indent=2, default=float))

print('unique optimizer-selected subsets : %d' % len(rows))
print('  already measured                : %d  (reuse, do not re-run)' % len(have))
print('  require new Qwen execution      : %d' % len(need))
print('     P1 nominal exact optimum     : %d' % len(p1))
print('     P2 nominal heuristic choice  : %d' % len(p2))
print('     P3 sensitivity-only          : %d' % len(p3))
print()
print('ALREADY MEASURED -- no execution needed')
h = '%-7s %-32s %-4s %10s %10s %9s %-12s'
print(h % ('id', 'categories', '|S|', 'pred(pp)', 'actual(pp)', 'resid', 'batch'))
print('-' * 92)
for r in have:
    print(h % (r['subset_id'], r['categories'], r['cardinality'],
               '%.4f' % r['predicted_error_pp'], '%.4f' % r['measured_error_pp'],
               '%+.4f' % (r['predicted_error_pp'] - r['measured_error_pp']), r['measured_batch']))
print()
print('REQUIRE EXECUTION')
h2 = '%-3s %-7s %-32s %-4s %10s %10s %-40s'
print(h2 % ('P', 'id', 'categories', '|S|', 'pred(pp)', 'pred T%', 'selected by'))
print('-' * 116)
for r in need:
    print(h2 % (r['priority'], r['subset_id'], r['categories'], r['cardinality'],
                '%.4f' % r['predicted_error_pp'], '%.3f%%' % r['predicted_token_percent'],
                r['selected_by'][:40]))
print()
print('cost: P1 only %d gen (~%.0f min) | P1+P2 %d gen (~%.0f min) | all %d gen (~%.0f min)'
      % (len(p1) * 56, len(p1) * 56 * 3.95 / 60, (len(p1) + len(p2)) * 56,
         (len(p1) + len(p2)) * 56 * 3.95 / 60, len(need) * 56, len(need) * 56 * 3.95 / 60))
print()
print('sensitivity-only selections NOT proposed for execution: %d subsets' % len(sens_only))
print('regimes skipped for having more than %d tied optima: %d' % (MAX_TIES, len(skipped_ties)))
for k in skipped_ties: print('   %s %s constraint %s -> %d ties (degenerate)' % (k['problem'], k['model'], k['constraint'], k['n_ties']))
print('PROPOSAL ONLY -- nothing materialised, nothing executed')
