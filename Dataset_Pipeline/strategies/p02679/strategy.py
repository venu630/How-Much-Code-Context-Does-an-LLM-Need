import math
import string
import itertools
from hypothesis import strategies as st

LIM = 10**18

EXAMPLES = [
    "3\n1 2\n-1 1\n2 -1\n",
    "10\n3 2\n3 2\n-1 1\n2 -1\n-3 -9\n-8 12\n7 7\n8 1\n8 2\n8 4\n",
    "1\n0 0\n",
    "1\n1000000000000000000 -1000000000000000000\n",
    "4\n0 0\n0 0\n1 0\n0 1\n",
    "6\n1 0\n-1 0\n0 1\n0 -1\n0 5\n-7 0\n",
    "5\n1000000000000000000 999999999999999999\n-999999999999999999 1000000000000000000\n-1000000000000000000 -1000000000000000000\n1000000000000000000 -1000000000000000000\n0 -1000000000000000000\n",
    "4\n2 -4\n-3 6\n4 2\n-6 -3\n",
]


@st.composite
def _point(draw, dirs):
    kind = draw(st.integers(0, 9))
    if kind == 0:
        return (0, 0)
    if kind == 1:
        a = draw(st.integers(-LIM, LIM))
        b = draw(st.integers(-LIM, LIM))
        return (a, b)
    if kind == 2:
        a = draw(st.sampled_from([0, 1, -1, LIM, -LIM]))
        b = draw(st.sampled_from([0, 1, -1, LIM, -LIM]))
        return (a, b)
    da, db = draw(st.sampled_from(dirs))
    if draw(st.booleans()):
        da, db = -db, da  # perpendicular
    m = max(abs(da), abs(db), 1)
    if draw(st.integers(0, 3)) == 0:
        k = draw(st.integers(1, LIM // m))
    else:
        k = draw(st.integers(1, 20))
    if draw(st.booleans()):
        k = -k
    return (da * k, db * k)


@st.composite
def _inputs(draw):
    nd = draw(st.integers(1, 6))
    dirs = []
    for _ in range(nd):
        a = draw(st.integers(-20, 20))
        b = draw(st.integers(-20, 20))
        if a == 0 and b == 0:
            a = 1
        dirs.append((a, b))
    n = draw(st.integers(1, 200))
    pts = [draw(_point(dirs)) for _ in range(n)]
    lines = [str(n)] + ["%d %d" % p for p in pts]
    return "\n".join(lines) + "\n"


def inputs():
    return _inputs()
