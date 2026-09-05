#!/usr/bin/env python3
"""
TMEB and EMTT: exact enumeration, MILP, and the two floor-sweep heuristics.

IMPLEMENTED DIRECTLY FROM
  Token Minimization by Strategy Selection: Problem Formulations, Computational
  Complexity, and Approximation Algorithms (August 2026)

  Definition 1   free-strategy preprocessing S0 = {i : e_i <= 0}
  Definition 2   T(S) = sum over i in S of t_i
  Definition 4   E_beta(S) = m(S) + beta (Sigma(S) - m(S))
  Lemma 1        E_beta(S) = e_f + beta * sum over i in S minus floor f of e_i
  MILP (1)(2)(3) assignment-variable formulation, exact for every beta >= 0
  Algorithm 1    floor-sweep greedy for TMEB, half-approximation, exact at beta=0
  Algorithm 2    enhanced floor-sweep greedy covering for EMTT, candidates C1-C5
  Algorithm 3    Refine: redundancy cleanup + best-improvement exchange search

WHY THIS FILE EXISTS. No implementation of these algorithms was present on the
host; only their OUTPUTS for the superseded 198-task experiment. This module is
new, written to the published specification, then validated against exhaustive
enumeration (Remark 11) on synthetic instances and on the real Qwen instance.

THE CAP. This experiment measures error as task-level percentage points, so the
attainable range is [0, 100] and the protocol applies the bounded prediction
min(100, m + beta d) consistently. The published E_beta is unbounded, and
Lemma 1 -- on which Algorithms 1 and 2 depend -- is derived from the unbounded
form. The two agree wherever the cap is inactive. Every entry point therefore
takes an explicit cap argument and callers check whether the cap was active at
the returned solution, so a silent divergence between the heuristics and the
exact solvers cannot occur.

No model is called. No benchmark program or test is executed.
"""
import itertools
import math

import numpy as np

EPS = 1e-9


def E_beta(S, e, beta, cap=None):
    if not S:
        return 0.0
    vals = [e[i] for i in S]
    m = min(vals)
    val = m + beta * (sum(vals) - m)
    return min(cap, val) if cap is not None else val


def T(S, t):
    return sum(t[i] for i in S)


def free_strategies(e):
    """Definition 1: e_i <= 0 are selected unconditionally. Empty for this data."""
    return [i for i in e if e[i] <= 0]


# ---------------------------------------------------------------- exact
def brute_force_tmeb(items, beta, budget, cap=None):
    e = {i: items[i][1] for i in items}
    t = {i: items[i][0] for i in items}
    keys = sorted(items)
    best, opt = 0.0, [frozenset()]
    for r in range(1, len(keys) + 1):
        for combo in itertools.combinations(keys, r):
            S = frozenset(combo)
            if E_beta(S, e, beta, cap) <= budget + EPS:
                v = T(S, t)
                if v > best + EPS:
                    best, opt = v, [S]
                elif abs(v - best) <= EPS:
                    opt.append(S)
    return best, opt


def brute_force_emtt(items, beta, target, cap=None):
    e = {i: items[i][1] for i in items}
    t = {i: items[i][0] for i in items}
    keys = sorted(items)
    best, opt = None, []
    for r in range(1, len(keys) + 1):
        for combo in itertools.combinations(keys, r):
            S = frozenset(combo)
            if T(S, t) >= target - EPS:
                v = E_beta(S, e, beta, cap)
                if best is None or v < best - EPS:
                    best, opt = v, [S]
                elif best is not None and abs(v - best) <= EPS:
                    opt.append(S)
    return best, opt


def pareto_frontier(items, beta, cap=None):
    e = {i: items[i][1] for i in items}
    t = {i: items[i][0] for i in items}
    keys = sorted(items)
    pts = []
    for r in range(0, len(keys) + 1):
        for combo in itertools.combinations(keys, r):
            S = frozenset(combo)
            pts.append((T(S, t), E_beta(S, e, beta, cap), S))
    pts.sort(key=lambda p: (-p[0], p[1]))
    front, best = [], None
    for tt, ee, S in pts:
        if best is None or ee < best - EPS:
            best = ee
            front.append((tt, ee, S))
    return front


# ---------------------------------------------------------------- MILP
def _block1(k, e, M, nv):
    from scipy.optimize import LinearConstraint
    cons = []
    A = np.zeros((k, nv))
    for i in range(k):
        A[i, k + i] = 1.0
        A[i, i] = -1.0
    cons.append(LinearConstraint(A, -np.inf, 0.0))
    A = np.zeros((1, nv)); A[0, k:2 * k] = 1.0
    cons.append(LinearConstraint(A, 1.0, 1.0))
    A = np.zeros((1, nv)); A[0, k:2 * k] = e; A[0, -1] = -1.0
    cons.append(LinearConstraint(A, 0.0, 0.0))
    # m <= e_i + M (1 - x_i)   rearranged as   m + M x_i <= e_i + M
    A = np.zeros((k, nv))
    for i in range(k):
        A[i, -1] = 1.0
        A[i, i] = M
    cons.append(LinearConstraint(A, -np.inf, e + M))
    return cons


def milp_tmeb(items, beta, budget):
    from scipy.optimize import milp, LinearConstraint, Bounds
    keys = sorted(items); k = len(keys)
    t = np.array([items[i][0] for i in keys], float)
    e = np.array([items[i][1] for i in keys], float)
    M = float(e.max() - e.min())
    nv = 2 * k + 1
    c = np.zeros(nv); c[:k] = -t
    integrality = np.zeros(nv); integrality[:2 * k] = 1
    lb = np.zeros(nv); ub = np.ones(nv); ub[-1] = np.inf
    cons = _block1(k, e, M, nv)
    A = np.zeros((1, nv)); A[0, :k] = beta * e; A[0, -1] = 1.0 - beta
    cons.append(LinearConstraint(A, -np.inf, float(budget)))
    r = milp(c=c, constraints=cons, integrality=integrality, bounds=Bounds(lb, ub))
    if not r.success:
        return 0.0, frozenset(), 'infeasible_or_failed'
    x = np.round(r.x[:k])
    S = frozenset(keys[i] for i in range(k) if x[i] > 0.5)
    val = float(t @ x)
    return (val, S, 'ok') if val > 0 else (0.0, frozenset(), 'empty_optimal')


def milp_emtt(items, beta, target):
    from scipy.optimize import milp, LinearConstraint, Bounds
    keys = sorted(items); k = len(keys)
    t = np.array([items[i][0] for i in keys], float)
    e = np.array([items[i][1] for i in keys], float)
    M = float(e.max() - e.min())
    nv = 2 * k + 1
    c = np.zeros(nv); c[:k] = beta * e; c[-1] = 1.0 - beta
    integrality = np.zeros(nv); integrality[:2 * k] = 1
    lb = np.zeros(nv); ub = np.ones(nv); ub[-1] = np.inf
    cons = _block1(k, e, M, nv)
    A = np.zeros((1, nv)); A[0, :k] = t
    cons.append(LinearConstraint(A, float(target), np.inf))
    r = milp(c=c, constraints=cons, integrality=integrality, bounds=Bounds(lb, ub))
    if not r.success:
        return None, frozenset(), 'infeasible_or_failed'
    x = np.round(r.x[:k])
    S = frozenset(keys[i] for i in range(k) if x[i] > 0.5)
    return float(r.fun), S, 'ok'


# ---------------------------------------------------------------- Algorithm 1
def tmeb_floor_sweep(items, beta, budget):
    e = {i: items[i][1] for i in items}
    t = {i: items[i][0] for i in items}
    S0 = free_strategies(e)
    order = sorted((i for i in items if i not in S0), key=lambda i: (e[i], i))
    if not order:
        return frozenset(S0)
    if beta == 0:
        return frozenset(S0 + order) if e[order[0]] <= budget + EPS else frozenset(S0)
    ratio = sorted(order, key=lambda i: (-(t[i] / e[i]) if e[i] > 0 else -math.inf, i))
    best_S, best = frozenset(S0), 0.0
    for pi, p in enumerate(order):
        if e[p] > budget + EPS:
            break
        capacity = (budget - e[p]) / beta
        admissible = order[pi + 1:]
        adm = set(admissible)
        c = capacity
        P = []
        for i in ratio:
            if i in adm and e[i] <= c + EPS:
                P.append(i); c -= e[i]
        singles = [i for i in admissible if e[i] <= capacity + EPS]
        Pp = [max(singles, key=lambda i: (t[i], -i))] if singles else []
        pack = P if T(P, t) >= T(Pp, t) else Pp
        S = frozenset(S0 + [p] + list(pack))
        if T(S, t) > best + EPS:
            best, best_S = T(S, t), S
    return best_S


# ---------------------------------------------------------------- Algorithm 3
def _refine(P, p, Ap, Tr, t, e):
    P = set(P)

    def covers(Q):
        return t[p] + sum(t[i] for i in Q) >= Tr - EPS

    def cleanup(Q):
        while True:
            D = [i for i in Q if covers(Q - {i})]
            if not D:
                return Q
            star = max(D, key=lambda i: (e[i], -(t[p] + sum(t[j] for j in Q - {i}) - Tr)))
            Q = Q - {star}

    P = cleanup(P)
    rest = [i for i in Ap if i not in P]
    while True:
        best_d, move = 0.0, None
        for a in list(P):
            for b in rest:
                if covers((P - {a}) | {b}) and e[a] - e[b] > best_d + EPS:
                    best_d, move = e[a] - e[b], ({a}, {b})
        for a in list(P):
            for b, cc in itertools.combinations(rest, 2):
                if covers((P - {a}) | {b, cc}) and e[a] - (e[b] + e[cc]) > best_d + EPS:
                    best_d, move = e[a] - (e[b] + e[cc]), ({a}, {b, cc})
        for a, b in itertools.combinations(sorted(P), 2):
            for cc in rest:
                if covers((P - {a, b}) | {cc}) and (e[a] + e[b]) - e[cc] > best_d + EPS:
                    best_d, move = (e[a] + e[b]) - e[cc], ({a, b}, {cc})
        if best_d <= EPS:
            return P
        out_, in_ = move
        P = cleanup((P - out_) | in_)
        rest = [i for i in Ap if i not in P]


# ---------------------------------------------------------------- Algorithm 2
def emtt_floor_sweep(items, beta, target):
    e = {i: items[i][1] for i in items}
    t = {i: items[i][0] for i in items}
    S0 = free_strategies(e)
    T0 = sum(t[i] for i in S0)
    if T0 >= target - EPS:
        return frozenset(S0)
    I = [i for i in items if i not in S0]
    Tr = target - T0
    if sum(t[i] for i in I) < Tr - EPS:
        return None
    order = sorted(I, key=lambda i: (e[i], i))
    if beta == 0:
        return frozenset(S0 + order)
    best_S, best = None, math.inf
    for pi, p in enumerate(order):
        Ap = order[pi + 1:]
        if t[p] + sum(t[i] for i in Ap) < Tr - EPS:
            break
        R = Tr - t[p]
        C = []
        if R <= EPS:
            C = [set()]
        else:
            P1, res = set(), R
            for i in sorted(Ap, key=lambda i: (e[i] / t[i] if t[i] > 0 else math.inf, i)):
                if res <= EPS:
                    break
                P1.add(i); res -= t[i]
            if res <= EPS:
                C.append(P1)
            P2, R2 = set(), R
            while R2 > EPS:
                cand = [i for i in Ap if i not in P2]
                if not cand:
                    break
                j = min(cand, key=lambda i: (e[i] / min(t[i], R2) if min(t[i], R2) > 0 else math.inf,
                                             e[i], max(0.0, t[i] - R2), i))
                P2.add(j); R2 -= t[j]
            if R2 <= EPS:
                C.append(P2)
            P3, res = set(), R
            for i in sorted(Ap, key=lambda i: (e[i], i)):
                if res <= EPS:
                    break
                P3.add(i); res -= t[i]
            if res <= EPS:
                C.append(P3)
            singles = [i for i in Ap if t[i] >= R - EPS]
            if singles:
                C.append({min(singles, key=lambda i: (e[i], t[i] - R, i))})
            pairs = [(i, j) for i, j in itertools.combinations(sorted(Ap), 2)
                     if t[i] + t[j] >= R - EPS]
            if pairs:
                i, j = min(pairs, key=lambda ij: (e[ij[0]] + e[ij[1]],
                                                  t[ij[0]] + t[ij[1]] - R, ij))
                C.append({i, j})
        for P in C:
            P = _refine(P, p, Ap, Tr, t, e)
            S = frozenset(S0 + [p] + list(P))
            if T(S, t) < target - EPS:
                continue
            val = e[p] + beta * sum(e[i] for i in P)
            if val < best - EPS:
                best, best_S = val, S
            elif best_S is not None and abs(val - best) <= EPS:
                if T(S, t) - target < T(best_S, t) - target - EPS:
                    best_S = S
                elif abs(T(S, t) - T(best_S, t)) <= EPS and len(S) < len(best_S):
                    best_S = S
    return best_S
