#!/usr/bin/env python3
"""
Exact and heuristic solvers for the NOMINAL cardinality-dependent surrogate.

WHY THIS FILE IS NEEDED. The published MILP formulations (2) and (3) and the two
floor-sweep algorithms are all specified for a CONSTANT beta. The frozen Qwen
surrogate is not constant: beta(r) = a + b(|S| - 2). Substituting it into the
objective gives m + a d + b (Sum_i x_i - 2) d, and the term (Sum_i x_i) * d is a
product of two linear expressions in x, so the published MILP is no longer a
linear program and Lemma 1 no longer yields a constant marginal cost beta e_i.
Running the published solvers unmodified on the nominal model would be wrong,
and reporting agreement from such a run would be meaningless.

CARDINALITY DECOMPOSITION. Because |S| takes only eleven values, the problem
splits exactly:

    optimum over all S  =  best over r in 1..11 of ( optimum over S with |S| = r )

and inside each slice beta(r) is a CONSTANT, so the published block (1) applies
verbatim with one added constraint Sum_i x_i = r. Eleven MILPs, each in the
published form, reproduce the nominal optimum exactly. This mirrors the floor
decomposition of Remark 8: fix the quantity that makes the objective nonlinear,
solve a standard program inside the slice, sweep, and take the best.

The heuristic extension follows the same idea: run Algorithm 1 or 2 once per
cardinality using that slice constant beta(r), score every returned candidate
under the true nominal model, discard the infeasible ones, and keep the best.
The returned subset need not have cardinality r, which is why each candidate is
re-scored nominally rather than trusted.

Brute force is model agnostic and is the ground truth throughout.

No model is called. No benchmark program or test is executed.
"""
import itertools
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import optimizers_v1 as O

EPS = 1e-9
CAP = 100.0


def E_nominal(S, e, a, b, cap=CAP):
    if not S:
        return 0.0
    vals = [e[i] for i in S]
    mn = min(vals)
    beta = max(0.0, a + b * (len(S) - 2))
    v = mn + beta * (sum(vals) - mn)
    return min(cap, v) if cap is not None else v


def brute_force_tmeb_nominal(items, a, b, budget, cap=CAP):
    e = {i: items[i][1] for i in items}
    t = {i: items[i][0] for i in items}
    keys = sorted(items)
    best, opt = 0.0, [frozenset()]
    for r in range(1, len(keys) + 1):
        for c in itertools.combinations(keys, r):
            S = frozenset(c)
            if E_nominal(S, e, a, b, cap) <= budget + EPS:
                v = O.T(S, t)
                if v > best + EPS:
                    best, opt = v, [S]
                elif abs(v - best) <= EPS:
                    opt.append(S)
    return best, opt


def brute_force_emtt_nominal(items, a, b, target, cap=CAP):
    e = {i: items[i][1] for i in items}
    t = {i: items[i][0] for i in items}
    keys = sorted(items)
    best, opt = None, []
    for r in range(1, len(keys) + 1):
        for c in itertools.combinations(keys, r):
            S = frozenset(c)
            if O.T(S, t) >= target - EPS:
                v = E_nominal(S, e, a, b, cap)
                if best is None or v < best - EPS:
                    best, opt = v, [S]
                elif abs(v - best) <= EPS:
                    opt.append(S)
    return best, opt


def _milp_slice(items, beta, r, budget=None, target=None):
    """Published block (1) plus the slice constraint sum_i x_i = r."""
    from scipy.optimize import milp, LinearConstraint, Bounds
    keys = sorted(items); k = len(keys)
    t = np.array([items[i][0] for i in keys], float)
    e = np.array([items[i][1] for i in keys], float)
    M = float(e.max() - e.min())
    nv = 2 * k + 1
    cons = O._block1(k, e, M, nv)
    A = np.zeros((1, nv)); A[0, :k] = 1.0
    cons.append(LinearConstraint(A, float(r), float(r)))
    integrality = np.zeros(nv); integrality[:2 * k] = 1
    lb = np.zeros(nv); ub = np.ones(nv); ub[-1] = np.inf
    if budget is not None:
        c = np.zeros(nv); c[:k] = -t
        A = np.zeros((1, nv)); A[0, :k] = beta * e; A[0, -1] = 1.0 - beta
        cons.append(LinearConstraint(A, -np.inf, float(budget)))
    else:
        c = np.zeros(nv); c[:k] = beta * e; c[-1] = 1.0 - beta
        A = np.zeros((1, nv)); A[0, :k] = t
        cons.append(LinearConstraint(A, float(target), np.inf))
    res = milp(c=c, constraints=cons, integrality=integrality, bounds=Bounds(lb, ub))
    if not res.success:
        return None, None
    x = np.round(res.x[:k])
    S = frozenset(keys[i] for i in range(k) if x[i] > 0.5)
    return S, float(t @ x) if budget is not None else float(res.fun)


def milp_tmeb_nominal(items, a, b, budget):
    e = {i: items[i][1] for i in items}
    t = {i: items[i][0] for i in items}
    best, bS = 0.0, frozenset()
    for r in range(1, len(items) + 1):
        beta = max(0.0, a + b * (r - 2))
        S, val = _milp_slice(items, beta, r, budget=budget)
        if S is None:
            continue
        if E_nominal(S, e, a, b) <= budget + EPS and O.T(S, t) > best + EPS:
            best, bS = O.T(S, t), S
    return best, bS


def milp_emtt_nominal(items, a, b, target):
    e = {i: items[i][1] for i in items}
    t = {i: items[i][0] for i in items}
    best, bS = math.inf, None
    for r in range(1, len(items) + 1):
        beta = max(0.0, a + b * (r - 2))
        S, val = _milp_slice(items, beta, r, target=target)
        if S is None:
            continue
        if O.T(S, t) >= target - EPS:
            v = E_nominal(S, e, a, b)
            if v < best - EPS:
                best, bS = v, S
    return (None, None) if bS is None else (best, bS)


def tmeb_heuristic_nominal(items, a, b, budget):
    """Algorithm 1 swept over the slice constants beta(r); candidates re-scored nominally."""
    e = {i: items[i][1] for i in items}
    t = {i: items[i][0] for i in items}
    best, bS = 0.0, frozenset()
    for r in range(1, len(items) + 1):
        beta = max(0.0, a + b * (r - 2))
        S = O.tmeb_floor_sweep(items, beta, budget)
        if S and E_nominal(S, e, a, b) <= budget + EPS and O.T(S, t) > best + EPS:
            best, bS = O.T(S, t), S
    return bS


def emtt_heuristic_nominal(items, a, b, target):
    """Algorithm 2 swept over the slice constants beta(r); candidates re-scored nominally."""
    e = {i: items[i][1] for i in items}
    t = {i: items[i][0] for i in items}
    best, bS = math.inf, None
    for r in range(1, len(items) + 1):
        beta = max(0.0, a + b * (r - 2))
        S = O.emtt_floor_sweep(items, beta, target)
        if S is None:
            continue
        if O.T(S, t) >= target - EPS:
            v = E_nominal(S, e, a, b)
            if v < best - EPS:
                best, bS = v, S
    return bS
