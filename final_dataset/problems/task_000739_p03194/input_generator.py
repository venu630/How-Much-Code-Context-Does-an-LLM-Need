import math
import string
import itertools
from hypothesis import strategies as st

# Note: the reference program crashes (defaultdict has no append) when P has a
# prime factor larger than sqrt(P). Only generate P whose prime factors are
# all <= sqrt(P).

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61,
          67, 71, 73, 79, 83, 89, 97, 101, 103, 997, 9973, 99991, 999983]

LIMIT = 10**12


def _build(factors):
    # factors: list of (prime, exp)
    d = {}
    P = 1
    for p, e in factors:
        for _ in range(e):
            if P * p > LIMIT:
                break
            P *= p
            d[p] = d.get(p, 0) + 1
    # fix condition: every prime factor squared <= P
    while d:
        mp = max(d)
        if mp * mp <= P:
            break
        if P * mp <= LIMIT:
            P *= mp
            d[mp] += 1
        else:
            P //= mp ** d[mp]
            del d[mp]
    return P, d


@st.composite
def _gen(draw):
    kind = draw(st.integers(0, 9))
    if kind == 0:
        P = 1
        d = {}
    else:
        k = draw(st.integers(1, 5))
        factors = []
        for _ in range(k):
            p = draw(st.sampled_from(PRIMES))
            e = draw(st.integers(1, 40))
            factors.append((p, e))
        P, d = _build(factors)
    nk = draw(st.integers(0, 5))
    if nk == 0:
        N = draw(st.integers(1, LIMIT))
    elif nk == 1 and d:
        N = draw(st.sampled_from(sorted(set(d.values()))))
    elif nk == 2 and d:
        N = max(1, draw(st.sampled_from(sorted(set(d.values())))) + draw(st.integers(-1, 1)))
    else:
        N = draw(st.integers(1, 45))
    return f"{N} {P}\n"


def inputs():
    return _gen()


EXAMPLES = [
    "3 24\n",
    "5 1\n",
    "4 972439611840\n",
    "1 1\n",
    "1 4\n",
    "1000000000000 1000000000000\n",
    "2 999966000289\n",
    "40 1099511627776\n",
    "2 36\n",
    "12 1000000000000\n",
]
