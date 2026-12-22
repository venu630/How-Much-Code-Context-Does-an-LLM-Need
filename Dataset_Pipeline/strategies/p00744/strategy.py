import math
import string
import itertools
from hypothesis import strategies as st

SAMPLE = """4 3
2 6 6 15
2 3 5
2 3
4 9
8 16 32
4 2
4 9 11 13
5 7
5 5
2 3 5 1001 1001
7 11 13 30 30
10 10
2 3 5 7 9 11 13 15 17 29
4 6 10 14 18 22 26 30 34 38
20 20
195 144 903 63 137 513 44 626 75 473
876 421 568 519 755 840 374 368 570 872
363 650 155 265 64 26 426 391 15 421
373 984 564 54 823 477 565 866 879 638
0 0
"""

SMALL_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
BIG_PRIMES = [9999991, 9999973, 9999971, 9999943, 9999937, 9999931, 9999929, 9999907, 9999901]


def _fmt_list(vals, chunk=10):
    lines = []
    for i in range(0, len(vals), chunk):
        lines.append(" ".join(map(str, vals[i:i + chunk])))
    return "\n".join(lines) + "\n"


def _dataset(blue, red, cb=10, cr=10):
    return f"{len(blue)} {len(red)}\n" + _fmt_list(blue, cb) + _fmt_list(red, cr)


EXAMPLES = [
    SAMPLE,
    _dataset([2], [2]) + "0 0\n",
    _dataset([2], [3]) + "0 0\n",
    _dataset([9999991], [9999991]) + _dataset([9999999], [9999991, 3]) + "0 0\n",
    _dataset([6] * 40, [6] * 30) + "0 0\n",
    _dataset([2 * k for k in range(1, 61)], [2 * k + 1 for k in range(1, 61)]) + "0 0\n",
    _dataset([p * q for p, q in itertools.product(SMALL_PRIMES[:10], SMALL_PRIMES[:10])][:100],
             [p for p in SMALL_PRIMES] * 6, 7, 13) + "0 0\n",
    _dataset(BIG_PRIMES * 5, [2, 3, 5] * 10 + BIG_PRIMES[:3]) + "0 0\n",
    _dataset([(k % 97) + 2 for k in range(150)], [((k * 37) % 997) + 2 for k in range(150)]) + "0 0\n",
]


@st.composite
def _value(draw):
    kind = draw(st.integers(0, 5))
    if kind == 0:
        return draw(st.integers(2, 100))
    if kind == 1:
        k = draw(st.integers(1, 4))
        ps = draw(st.lists(st.sampled_from(SMALL_PRIMES), min_size=k, max_size=k))
        v = 1
        for p in ps:
            v *= p
        return max(2, min(v, 9999999))
    if kind == 2:
        return draw(st.sampled_from(BIG_PRIMES))
    if kind == 3:
        return draw(st.integers(2, 9999999))
    if kind == 4:
        return draw(st.integers(2, 1000))
    p = draw(st.sampled_from(SMALL_PRIMES))
    return p * draw(st.integers(1, 9999999 // p))


@st.composite
def _ds(draw):
    big = draw(st.booleans())
    hi = 70 if big else 8
    m = draw(st.integers(1, hi))
    n = draw(st.integers(1, hi))
    blue = draw(st.lists(_value(), min_size=m, max_size=m))
    red = draw(st.lists(_value(), min_size=n, max_size=n))
    cb = draw(st.integers(1, 12))
    cr = draw(st.integers(1, 12))
    return _dataset(blue, red, cb, cr)


@st.composite
def _all(draw):
    k = draw(st.integers(1, 4))
    parts = [draw(_ds()) for _ in range(k)]
    return "".join(parts) + "0 0\n"


def inputs():
    return _all()
