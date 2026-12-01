import math
import string
import itertools
from hypothesis import strategies as st

MAXV = 10 ** 18

EXAMPLES = [
    "2 3\n",
    "10 100\n",
    "1 1000000000000000000\n",
    "1 1\n",
    "1000000000000000000 1000000000000000000\n",
    "576460752303423488 1000000000000000000\n",
    "5 6\n",
    "600000000000000000 700000000000000000\n",
    "3 1000\n",
    "8 15\n",
]


@st.composite
def _same_bitlen(draw):
    k = draw(st.integers(min_value=0, max_value=59))
    lo = 1 << k
    hi = min((1 << (k + 1)) - 1, MAXV)
    a = draw(st.integers(min_value=lo, max_value=hi))
    b = draw(st.integers(min_value=lo, max_value=hi))
    return min(a, b), max(a, b)


@st.composite
def _general(draw):
    a = draw(st.integers(min_value=1, max_value=MAXV))
    b = draw(st.integers(min_value=1, max_value=MAXV))
    return min(a, b), max(a, b)


@st.composite
def _small(draw):
    a = draw(st.integers(min_value=1, max_value=2000))
    b = draw(st.integers(min_value=1, max_value=2000))
    return min(a, b), max(a, b)


@st.composite
def _boundary(draw):
    def val():
        k = draw(st.integers(min_value=0, max_value=59))
        d = draw(st.integers(min_value=-2, max_value=2))
        v = (1 << k) + d
        return max(1, min(MAXV, v))
    a = val()
    b = draw(st.one_of(st.just(None), st.integers(min_value=1, max_value=MAXV)))
    if b is None:
        b = val()
    return min(a, b), max(a, b)


@st.composite
def _equal(draw):
    a = draw(st.one_of(st.integers(min_value=1, max_value=100),
                       st.integers(min_value=1, max_value=MAXV)))
    return a, a


@st.composite
def _gen(draw):
    L, R = draw(st.one_of(_same_bitlen(), _same_bitlen(), _general(),
                          _small(), _boundary(), _equal()))
    return f"{L} {R}\n"


def inputs():
    return _gen()
