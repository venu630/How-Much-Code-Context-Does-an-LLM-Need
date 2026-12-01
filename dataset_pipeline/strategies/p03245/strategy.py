import math
import string
import itertools
from hypothesis import strategies as st

LIM = 10**9

EXAMPLES = [
    "3\n-1 0\n0 3\n2 -1\n",
    "5\n0 0\n1 0\n2 0\n3 0\n4 0\n",
    "2\n1 1\n1 1\n",
    "3\n-7 -3\n7 3\n-3 -7\n",
    "1\n0 0\n",
    "1\n3 2\n",
    "4\n3 2\n-7 6\n15 -14\n1000000000 999999999\n",
    "3\n1000000000 1000000000\n-1000000000 -1000000000\n1000000000 -1000000000\n",
    "2\n1073741 1048574\n-999999999 -536870910\n",
    "1\n3 0\n",
]


def _coord():
    small = st.integers(-10, 10)
    big = st.integers(-LIM, LIM)
    # numbers with runs of set bits (good for the carry-propagation branch)
    runs = st.builds(
        lambda a, b, s: s * (((1 << b) - 1) << a) if (((1 << b) - 1) << a) <= LIM - 2 else s * ((1 << b) - 1),
        st.integers(0, 10), st.integers(1, 18), st.sampled_from([1, -1]),
    )
    edge = st.sampled_from([0, 1, -1, 2, -2, 3, -3, LIM, -LIM, LIM - 1, -LIM + 1])
    return st.one_of(small, big, runs, edge)


@st.composite
def _point(draw, par, force_region):
    if force_region:
        # make x odd with consecutive low bits set and y sharing bits -> hits region
        k = draw(st.integers(1, 20))
        x = (1 << (k + 1)) - 1
        y = draw(st.integers(0, (1 << k) - 1)) * 2 | 2
        x = min(x, LIM - 1)
        if x % 2 == 0:
            x -= 1
        if (x + y) % 2 != 1:
            y += 1
        if draw(st.booleans()):
            x = -x
        if draw(st.booleans()):
            y = -y
        # adjust to required parity
        if (x + y) % 2 != par:
            x = x + 1 if x < LIM else x - 1
        return x, y
    x = draw(_coord())
    y = draw(_coord())
    if (x + y) % 2 != par:
        if y < LIM:
            y += 1
        else:
            y -= 1
    return x, y


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 40), st.integers(1, 200)))
    par = draw(st.integers(0, 1))
    pts = []
    for _ in range(n):
        fr = draw(st.integers(0, 2)) == 0
        pts.append(draw(_point(par, fr)))
    # occasionally break parity to produce -1
    if n >= 2 and draw(st.integers(0, 9)) == 0:
        i = draw(st.integers(0, n - 1))
        x, y = pts[i]
        y = y + 1 if y < LIM else y - 1
        pts[i] = (x, y)
    # occasionally duplicate points
    if n >= 2 and draw(st.booleans()):
        i = draw(st.integers(0, n - 1))
        j = draw(st.integers(0, n - 1))
        pts[j] = pts[i]
    lines = [str(n)] + ["%d %d" % p for p in pts]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
