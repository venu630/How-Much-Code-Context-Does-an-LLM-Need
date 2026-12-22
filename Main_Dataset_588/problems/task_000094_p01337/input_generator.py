import math
import itertools
import string
from hypothesis import strategies as st

EXAMPLES = [
    "2\n1 3 3 1\n-10 0 0 0\n",
    "1\n1 0 0 0\n",
    "3\n1 -6 11 -6\n-1 6 -11 6\n1 6 11 6\n",
    "4\n1 0 -1 0\n2 -4 2 0\n1 -3 3 -1\n-1 0 1 0\n",
    "5\n100 100 100 100\n-100 -100 -100 -100\n1 1 1 1\n100 -100 -100 100\n-100 100 100 -100\n",
    "3\n1 0 1 0\n1 0 -3 2\n1 -1 -1 1\n",
    "6\n1 -2 1 0\n1 0 0 -1\n1 0 0 1\n-1 0 0 -100\n3 0 0 0\n1 2 1 0\n",
    "2\n4 -12 9 0\n1 0 -100 0\n",
]


def _coef():
    return st.integers(-100, 100)


@st.composite
def _from_roots(draw):
    for _ in range(20):
        a = draw(st.sampled_from([1, -1, 2, -2, 3, 1, -1]))
        rs = [draw(st.integers(-5, 5)) for _ in range(3)]
        if draw(st.booleans()):
            rs[1] = rs[0]
        r1, r2, r3 = rs
        b = -a * (r1 + r2 + r3)
        c = a * (r1 * r2 + r1 * r3 + r2 * r3)
        d = -a * r1 * r2 * r3
        if all(-100 <= v <= 100 for v in (b, c, d)):
            return (a, b, c, d)
    return (1, -6, 11, -6)


@st.composite
def _region_line(draw):
    # b^2 >= 3ac ensures derivative has real roots
    for _ in range(30):
        a = draw(_coef().filter(lambda v: v != 0))
        b = draw(_coef())
        c = draw(_coef())
        if b * b >= 3 * a * c:
            d = draw(_coef())
            return (a, b, c, d)
    return (1, 0, -1, 0)


@st.composite
def _any_line(draw):
    a = draw(_coef().filter(lambda v: v != 0))
    b = draw(_coef())
    c = draw(_coef())
    d = draw(_coef())
    return (a, b, c, d)


@st.composite
def _small_line(draw):
    a = draw(st.integers(-3, 3).filter(lambda v: v != 0))
    b = draw(st.integers(-3, 3))
    c = draw(st.integers(-3, 3))
    d = draw(st.integers(-3, 3))
    return (a, b, c, d)


@st.composite
def _input(draw):
    n = draw(st.integers(1, 30))
    line = st.one_of(_from_roots(), _region_line(), _region_line(), _any_line(), _small_line())
    lines = [draw(line) for _ in range(n)]
    out = [str(n)] + [" ".join(map(str, t)) for t in lines]
    return "\n".join(out) + "\n"


def inputs():
    return _input()
