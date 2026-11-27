import math
import string
import itertools
from hypothesis import strategies as st

LIMIT = 10**10
MAXA = 10**9


def compute_l(a):
    g = abs(a[0])
    l = abs(a[0])
    for v in a[1:]:
        g = math.gcd(g, abs(v))
        l *= abs(v) // g
    return l


def fmt(a_high_first):
    n = len(a_high_first) - 1
    return str(n) + "\n" + "".join(str(v) + "\n" for v in a_high_first)


EXAMPLES = [
    "2\n7\n-7\n14\n",
    "3\n1\n4\n1\n5\n",
    "0\n998244353\n",
    "0\n-1\n",
    "0\n1000000000\n",
    "1\n2\n2\n",
    "2\n1\n1\n2\n",
    "3\n1\n3\n-1\n6\n",
    "200\n" + "1\n" * 201,
    "200\n" + "998244353\n" * 201,
]


def nonzero(lo, hi):
    return st.integers(lo, hi).filter(lambda x: x != 0)


@st.composite
def random_mode(draw):
    n = draw(st.one_of(st.integers(0, 5), st.integers(0, 30), st.integers(0, 200)))
    first = draw(st.one_of(nonzero(-20, 20), nonzero(-MAXA, MAXA),
                           st.sampled_from([1, -1, 2, 6, 30, 210, 998244353, -1000000000])))
    a = [first]
    g = abs(first)
    l = abs(first)
    for _ in range(n):
        kind = draw(st.integers(0, 3))
        if kind == 0:
            m = draw(st.integers(1, 5))
            v = g * m
            if v > MAXA:
                v = g
            v *= draw(st.sampled_from([1, -1]))
        elif kind == 1:
            v = draw(nonzero(-20, 20))
        elif kind == 2:
            v = draw(nonzero(-MAXA, MAXA))
        else:
            v = g * draw(st.sampled_from([1, -1]))
        ng = math.gcd(g, abs(v))
        nl = l * (abs(v) // ng)
        if nl > LIMIT:
            v = g * draw(st.sampled_from([1, -1]))
            ng = g
            nl = l
        a.append(v)
        g, l = ng, nl
    return a


@st.composite
def structured_mode(draw):
    p = draw(st.sampled_from([2, 3, 5, 7]))
    n = draw(st.one_of(st.integers(1, 12), st.integers(1, 200)))
    coef = [0] * (n + 1)
    coef[0] = p * draw(st.integers(1, 3)) * draw(st.sampled_from([1, -1]))
    for e in range(1, n + 1):
        coef[e] = draw(st.sampled_from([1, -1]))
    classes = {}
    for e in range(1, n + 1):
        c = (e - 1) % (p - 1) if p > 1 else 0
        classes.setdefault(c, []).append(e)
    for c, members in classes.items():
        last = members[-1]
        s = sum(coef[e] for e in members) - coef[last]
        v = (-s) % p
        if v == 0:
            v = p * draw(st.sampled_from([1, -1]))
        elif draw(st.booleans()):
            v = v - p
        if v == 0:
            v = p
        coef[last] = v
    a = coef[::-1]
    F = draw(st.sampled_from([1, 1, 1, 2, 3, 6, 11, 101]))
    if F > 1:
        if max(abs(x) for x in a) * F <= MAXA and compute_l(a) * F <= LIMIT:
            a = [x * F for x in a]
    if compute_l(a) > LIMIT:
        a = [x // abs(x) if abs(x) != 0 else 1 for x in a]
        a = [x * p for x in a]
    return a


@st.composite
def bigprime_mode(draw):
    P = draw(st.sampled_from([998244353, 1000000007 - 8, 999999937, 10007, 99991, 9973, 10009]))
    n = draw(st.one_of(st.integers(0, 5), st.integers(0, 200)))
    a = [P * draw(st.sampled_from([1, -1])) for _ in range(n + 1)]
    return a


@st.composite
def _inputs(draw):
    mode = draw(st.integers(0, 2))
    if mode == 0:
        a = draw(random_mode())
    elif mode == 1:
        a = draw(structured_mode())
    else:
        a = draw(bigprime_mode())
    # safety: all nonzero, within range, l bounded
    a = [v if v != 0 else 1 for v in a]
    a = [max(-MAXA, min(MAXA, v)) for v in a]
    if compute_l(a) > LIMIT:
        a = [1 if v > 0 else -1 for v in a]
    return fmt(a)


def inputs():
    return _inputs()
