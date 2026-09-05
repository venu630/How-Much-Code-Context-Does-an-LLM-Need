#!/usr/bin/env python3
"""
STAGE 9 -- adaptive calibration batch: 4 MATCHED PAIRS (PROPOSAL ONLY).

  NO dataset is materialised.  NO Qwen is executed.

WHY PAIRS. Stage 8 showed the min-anchored family is admissible (zero floor
violations, smallest margin 9.0 failed tasks) but predicts poorly out of sample
(best CV MAE 10.09 pp = 5.65 failed tasks). The diagnosis is that E_beta is a
function of (m_S, Sigma_e) alone, so any two subsets sharing those inputs must
receive the same prediction -- yet measured pairs with near-identical Sigma_e
differ by up to 30.4 pp (17 failed tasks), including a pair in which NEITHER
subset contains category 08. A matched-pair design isolates exactly that: hold
|S|, m_S, Sigma_e and the additive token reduction as close as possible, vary
only WHICH categories are present, and measure the gap. Every pair is a direct
test of whether composition carries information the surrogate discards.

MATCHING RULES (hard constraints)
  same cardinality |S|
  same m_S exactly (m_S takes only 9 distinct values, so equality is attainable)
  Jaccard distance between the two category sets >= MIN_JACCARD
  neither member already measured in calibration, and neither member is one of
  the 6 reserved validation subsets

RANKING (lexicographic, v2)
  1. |dSigma_e|      minimise first -- exact equality is attainable because every
                     e_i is an integer multiple of 100/56, so Sigma_e is too
  2. |dT_pred|       minimise next, in percent of the corrected 54924 baseline
  3. Jaccard         maximise -- the more the composition differs at matched
                     inputs, the sharper the test
  4. disagreement    maximise last; it is REPORTED for every subset but is not
                     allowed to buy away matching quality, because the purpose
                     of the design is to isolate composition at held-constant
                     model inputs
  Ties are broken by lower subset ids so the design is reproducible.

  v3 NON-REDUNDANCY. Two pairs whose members differ by the SAME symmetric
  difference are the same experiment run twice at different cardinality: v2
  returned {02,03,04,07} vs {01,06,08,11} for both 08-contrast pairs, the second
  being the first with category 05 removed from both members. That is a
  replication, not an independent test, and it wastes half the batch. v3 rejects
  a pair whose (A minus B, B minus A) signature has already been used.

  v1 minimised a weighted sum that included disagreement, which accepted
  |dSigma_e| = 1.7857 pp (one failed task) on the two 08-contrast pairs when
  exactly matched alternatives exist. v2 refuses that trade.

COMPOSITION REQUIREMENTS (from the approved brief)
  at least 2 pairs contrasting 08-present against 08-absent
  at least 1 pair in which NEITHER member contains 08
  at least 1 pair with |S| >= 6, the region currently holding n = 1 per size

Read-only. No model call, no benchmark execution, no test execution.
"""
import csv, itertools, json, math
from datetime import datetime, timezone
from pathlib import Path

NEW = Path('/ourdisk/hpc/synergy/research6302/dont_archive/qwen_combination_error_calibration')
BASELINE = 54924
MIN_JACCARD = 0.5
W_TOK = 1.0
W_DIS = 0.5
CAP = 100.0

# fitted on calibration only, from surrogate/qwen_beta_fit_diagnostics.json
A_BETA = 0.5592540641406593
B_GROUPS = [[2], [3], [4, 5], [6, 7, 8], [9, 10, 11]]
B_BETAS = [0.8252543372123538, 0.8627122632977683, 0.5329570095290662,
           0.6050778134735031, 0.4731603236088629]
C_A, C_B = 0.7331096629920923, -0.03159445394365884


def pred_A(m, d, r): return min(CAP, m + A_BETA * d)
def pred_B(m, d, r):
    for g, b in zip(B_GROUPS, B_BETAS):
        if r in g:
            return min(CAP, m + b * d)
    return min(CAP, m + B_BETAS[-1] * d)
def pred_C(m, d, r): return min(CAP, m + max(0.0, C_A + C_B * (r - 2)) * d)


feats = [x for x in csv.DictReader((NEW / 'subset_space/qwen_all_subset_features_v2.csv').open())
         if x['is_empty'] == 'False']
measured = {x['subset_id'] for x in csv.DictReader(
    (NEW / 'calibration/qwen_calibration_combination_results_v1.csv').open())}
reserved = {x['subset_id'] for x in csv.DictReader(
    (NEW / 'validation/proposals/qwen_final_validation_subsets.csv').open())}
print('already measured (calibration): %d' % len(measured))
print('reserved validation (untouched): %d  %s' % (len(reserved), sorted(reserved)))

pool = []
for x in feats:
    sid = x['subset_id']
    if sid in measured or sid in reserved:
        continue
    cats = frozenset(int(c) for c in x['category_ids'].split('+'))
    r = int(x['cardinality'])
    if r < 2:
        continue
    m = float(x['m_S']); d = float(x['d_S'])
    pa, pb, pc = pred_A(m, d, r), pred_B(m, d, r), pred_C(m, d, r)
    pool.append(dict(subset_id=sid, cats=cats, size=r, m=m, d=d,
                     sum_e=float(x['sum_error_pp']),
                     tt=int(x['T_pred_tokens']), tp=float(x['T_pred_percent']),
                     names=x['category_names'],
                     pA=pa, pB=pb, pC=pc,
                     spread=max(pa, pb, pc) - min(pa, pb, pc)))
print('candidate pool (excludes measured and reserved, |S|>=2): %d' % len(pool))

by_key = {}
for p in pool:
    by_key.setdefault((p['size'], round(p['m'], 6)), []).append(p)

def jac(a, b): return 1.0 - len(a & b) / len(a | b)

pairs = []
for key, group in by_key.items():
    for a, b in itertools.combinations(group, 2):
        j = jac(a['cats'], b['cats'])
        if j < MIN_JACCARD:
            continue
        dsum = abs(a['sum_e'] - b['sum_e'])
        dtok = abs(a['tp'] - b['tp'])
        dis = 0.5 * (a['spread'] + b['spread'])
        mismatch = dsum + W_TOK * dtok
        pairs.append(dict(a=a, b=b, size=key[0], m=key[1], jaccard=j,
                          d_sum_e=dsum, d_tok_pct=dtok,
                          d_tok_abs=abs(a['tt'] - b['tt']),
                          disagreement=dis, mismatch=mismatch,
                          score=mismatch - W_DIS * dis,
                          has8_a=8 in a['cats'], has8_b=8 in b['cats']))
print('candidate matched pairs (same |S|, same m_S, Jaccard >= %.2f): %d' % (MIN_JACCARD, len(pairs)))
pairs.sort(key=lambda p: (round(p['d_sum_e'], 6), round(p['d_tok_pct'], 6),
                          -round(p['jaccard'], 6), -round(p['disagreement'], 6),
                          p['a']['subset_id'], p['b']['subset_id']))

def contrast(p): return p['has8_a'] != p['has8_b']
def neither(p): return (not p['has8_a']) and (not p['has8_b'])

chosen, used, signatures = [], set(), set()

def signature(p):
    ac, bc = p['a']['cats'], p['b']['cats']
    return frozenset([frozenset(ac - bc), frozenset(bc - ac)])

def take(pred, label):
    for p in pairs:
        if p['a']['subset_id'] in used or p['b']['subset_id'] in used:
            continue
        if signature(p) in signatures:
            continue
        if pred(p):
            p['requirement'] = label
            chosen.append(p)
            used.add(p['a']['subset_id']); used.add(p['b']['subset_id'])
            signatures.add(signature(p))
            return True
    return False

ok = []
ok.append(take(lambda p: contrast(p) and p['size'] >= 6, 'R1: 08 contrast, |S|>=6'))
ok.append(take(lambda p: contrast(p) and p['size'] <= 5, 'R2: 08 contrast, |S|<=5'))
ok.append(take(lambda p: neither(p) and p['size'] <= 5, 'R3: neither contains 08'))
ok.append(take(lambda p: neither(p) and p['size'] >= 6, 'R4: neither contains 08, |S|>=6')
          or take(lambda p: p['size'] >= 6, 'R4: second pair at |S|>=6'))
if not all(ok):
    raise SystemExit('could not satisfy every composition requirement: %s' % ok)

rows = []
for pi, p in enumerate(chosen, 1):
    for role, s in (('A', p['a']), ('B', p['b'])):
        rows.append(dict(
            pair=pi, requirement=p['requirement'], role=role,
            subset_id=s['subset_id'],
            categories='+'.join('%02d' % c for c in sorted(s['cats'])),
            category_names=s['names'], size=s['size'],
            contains_08=8 in s['cats'],
            m_S=round(s['m'], 6), sum_error_pp=round(s['sum_e'], 6), d_S=round(s['d'], 6),
            T_pred_tokens=s['tt'], T_pred_percent=round(s['tp'], 6),
            pred_A_global=round(s['pA'], 4), pred_B_coarse=round(s['pB'], 4),
            pred_C_smooth=round(s['pC'], 4),
            model_disagreement_pp=round(s['spread'], 4),
            model_disagreement_tasks=round(s['spread'] / (100 / 56.0), 3),
            pair_jaccard=round(p['jaccard'], 6),
            pair_delta_sum_e_pp=round(p['d_sum_e'], 6),
            pair_delta_T_pred_tokens=p['d_tok_abs'],
            pair_delta_T_pred_percent=round(p['d_tok_pct'], 6)))

out = NEW / 'calibration/proposals/qwen_beta_calibration_batch02_pairs.csv'
with out.open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

meta = dict(experiment='qwen_combination_error_calibration',
            stage='STAGE 9 -- adaptive calibration, 4 matched pairs PROPOSAL',
            generated_at=datetime.now(timezone.utc).isoformat(),
            status='PROPOSED - NOT APPROVED, NOT MATERIALISED, NOT EXECUTED',
            n_subsets=len(rows), n_pairs=len(chosen),
            candidate_pool=len(pool), candidate_pairs=len(pairs),
            excluded_measured=sorted(measured), excluded_reserved=sorted(reserved),
            hard_constraints=dict(same_cardinality=True, same_m_S=True,
                                  distinct_symmetric_difference=True,
                                  min_jaccard=MIN_JACCARD,
                                  excludes_measured_and_reserved=True),
            ranking=dict(scheme='lexicographic',
                         order=['minimise |dSigma_e|', 'minimise |dT_pred_percent|',
                                'maximise Jaccard', 'maximise disagreement'],
                         disagreement_role='reported, never traded against matching quality',
                         tie_break='lower subset ids'),
            fitted_models_used=dict(A_global_beta=A_BETA,
                                    B_coarse=dict(groups=B_GROUPS, betas=B_BETAS),
                                    C_smooth=dict(a=C_A, b=C_B)),
            estimated_qwen_generations=len(rows) * 56,
            estimated_generation_minutes=round(len(rows) * 56 * 3.95 / 60.0, 1),
            no_datasets_materialised=True, no_qwen_execution=True,
            reserved_validation_untouched=True)
(NEW / 'calibration/proposals/qwen_beta_calibration_batch02_pairs_metadata.json').write_text(
    json.dumps(meta, indent=2))

print()
print('PROPOSED STAGE 9 BATCH -- 4 matched pairs, 8 subsets')
print()
for pi, p in enumerate(chosen, 1):
    print('PAIR %d  [%s]   |S|=%d   m_S=%.4f   Jaccard=%.3f' %
          (pi, p['requirement'], p['size'], p['m'], p['jaccard']))
    h = '   %-6s %-30s %8s %8s %9s %9s %9s %9s %8s'
    print(h % ('id', 'categories', 'sum_e', 'T_pred%', 'predA', 'predB', 'predC', 'spread', '08?'))
    for s in (p['a'], p['b']):
        print(h % (s['subset_id'], '+'.join('%02d' % c for c in sorted(s['cats'])),
                   '%.4f' % s['sum_e'], '%.3f' % s['tp'], '%.3f' % s['pA'], '%.3f' % s['pB'],
                   '%.3f' % s['pC'], '%.3f' % s['spread'], 'YES' if 8 in s['cats'] else 'no'))
    print('   matching: d(sum_e) = %.4f pp   d(T_pred) = %d tokens (%.3f pp of baseline)   '
          'mean model disagreement = %.3f pp' %
          (p['d_sum_e'], p['d_tok_abs'], p['d_tok_pct'], p['disagreement']))
    print()
print('cost: %d subsets x 56 tasks = %d Qwen generations (~%.1f min generation)'
      % (len(rows), len(rows) * 56, len(rows) * 56 * 3.95 / 60.0))
print('proposal: %s' % out)
print('STATUS: PROPOSAL ONLY - nothing materialised, nothing executed')
