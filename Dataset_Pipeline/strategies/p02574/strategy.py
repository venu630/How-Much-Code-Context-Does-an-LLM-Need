# MASK_UNREACHABLE
import math
import string
import itertools
from hypothesis import strategies as st

PRIMES = [p for p in range(2, 1000) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
BIG_PRIMES = [999983, 999979, 999961, 999959, 999953, 100003, 100019, 100043, 65537]


def _fmt(arr):
    return f"{len(arr)}\n{' '.join(map(str, arr))}\n"


EXAMPLES = [
    "3\n3 4 5\n",
    "3\n6 10 15\n",
    "3\n6 10 16\n",
    "2\n1 1\n",
    "2\n1000000 1000000\n",
    "2\n999983 999979\n",
    "3\n100000 100001 100003\n",
    _fmt([1] * 200),
    _fmt([2 * (i + 1) for i in range(200)]),
    _fmt(PRIMES[:150] + [1] * 50),
]


@st.composite
def _pairwise(draw):
    n = draw(st.integers(2, 150))
    ps = draw(st.lists(st.sampled_from(PRIMES + BIG_PRIMES), min_size=n, max_size=n, unique=True))
    arr = []
    for p in ps:
        k = draw(st.integers(1, 3))
        v = p
        while k > 1 and v * p <= 10 ** 6:
            v *= p
            k -= 1
        arr.append(v)
    if draw(st.booleans()):
        arr[draw(st.integers(0, n - 1))] = 1
    return arr


@st.composite
def _notcoprime(draw):
    n = draw(st.integers(2, 200))
    g = draw(st.sampled_from(PRIMES[:20] + [6, 30, 210, 1000]))
    lim = 10 ** 6 // g
    arr = draw(st.lists(st.integers(1, lim), min_size=n, max_size=n))
    return [g * x for x in arr]


@st.composite
def _setwise(draw):
    n = draw(st.integers(3, 200))
    small = PRIMES[:15]
    arr = []
    for _ in range(n):
        k = draw(st.integers(1, 3))
        ps = draw(st.lists(st.sampled_from(small), min_size=k, max_size=k, unique=True))
        v = 1
        for p in ps:
            v *= p
        arr.append(v)
    return arr


@st.composite
def _random(draw):
    n = draw(st.integers(2, 200))
    hi = draw(st.sampled_from([10, 100, 10 ** 6]))
    return draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))


def inputs():
    return st.one_of(_pairwise(), _notcoprime(), _setwise(), _random()).map(_fmt)
