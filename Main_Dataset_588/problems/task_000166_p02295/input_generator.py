import math
import string
import itertools
from hypothesis import strategies as st

LIM = 10000


def _cross(ax, ay, bx, by):
    return ax * by - ay * bx


def _valid(q):
    x0, y0, x1, y1, x2, y2, x3, y3 = q
    for v in q:
        if v < -LIM or v > LIM:
            return False
    if (x0, y0) == (x1, y1) or (x2, y2) == (x3, y3):
        return False
    if _cross(x1 - x0, y1 - y0, x3 - x2, y3 - y2) == 0:
        return False
    d1 = _cross(x3 - x2, y3 - y2, x0 - x2, y0 - y2)
    d2 = _cross(x3 - x2, y3 - y2, x1 - x2, y1 - y2)
    d3 = _cross(x1 - x0, y1 - y0, x2 - x0, y2 - y0)
    d4 = _cross(x1 - x0, y1 - y0, x3 - x0, y3 - y0)
    return d1 * d2 <= 0 and d3 * d4 <= 0


FALLBACK = (0, 0, 2, 0, 1, 1, 1, -1)


@st.composite
def _query(draw):
    mode = draw(st.integers(0, 4))
    if mode == 0:
        r = draw(st.sampled_from([3, 10, 100, LIM]))
        c = st.integers(-r, r)
        q = tuple(draw(c) for _ in range(8))
        if _valid(q):
            return q
        # swap endpoints to try and fix: fall through to midpoint construction
    if mode in (0, 1):
        r = draw(st.sampled_from([3, 50, 3333]))
        c = st.integers(-r, r)
        x0, y0, x1, y1, x2, y2 = (draw(c) for _ in range(6))
        x3, y3 = x0 + x1 - x2, y0 + y1 - y2
        q = (x0, y0, x1, y1, x2, y2, x3, y3)
        if _valid(q):
            return q
        return FALLBACK
    if mode == 2:
        # shared endpoint
        r = draw(st.sampled_from([5, 1000, LIM]))
        c = st.integers(-r, r)
        x0, y0, x1, y1, x3, y3 = (draw(c) for _ in range(6))
        which = draw(st.integers(0, 3))
        if which == 0:
            q = (x0, y0, x1, y1, x0, y0, x3, y3)
        elif which == 1:
            q = (x0, y0, x1, y1, x3, y3, x1, y1)
        elif which == 2:
            q = (x0, y0, x1, y1, x3, y3, x0, y0)
        else:
            q = (x0, y0, x1, y1, x1, y1, x3, y3)
        if _valid(q):
            return q
        return FALLBACK
    if mode == 3:
        # axis-aligned crossing
        a = draw(st.integers(-LIM, LIM - 1))
        b = draw(st.integers(a + 1, LIM))
        c = draw(st.integers(-LIM, LIM - 1))
        d = draw(st.integers(c + 1, LIM))
        xv = draw(st.integers(a, b))
        yh = draw(st.integers(c, d))
        q = (a, yh, b, yh, xv, c, xv, d)
        if draw(st.booleans()):
            q = (q[2], q[3], q[0], q[1], q[6], q[7], q[4], q[5])
        if _valid(q):
            return q
        return FALLBACK
    # extreme coordinates
    v = st.sampled_from([-LIM, LIM, 0, -LIM + 1, LIM - 1])
    q = tuple(draw(v) for _ in range(8))
    if _valid(q):
        return q
    q2 = (-LIM, -LIM, LIM, LIM, -LIM, LIM, LIM, -LIM)
    return q2


@st.composite
def _inp(draw):
    qs = draw(st.lists(_query(), min_size=1, max_size=40))
    lines = [str(len(qs))] + [" ".join(map(str, q)) for q in qs]
    return "\n".join(lines) + "\n"


def inputs():
    return _inp()


EXAMPLES = [
    "3\n0 0 2 0 1 1 1 -1\n0 0 1 1 0 1 1 0\n0 0 1 1 1 0 0 1\n",
    "1\n0 0 1 0 0 0 0 1\n",
    "1\n-10000 -10000 10000 10000 -10000 10000 10000 -10000\n",
    "2\n-10000 0 10000 0 0 -10000 0 10000\n10000 10000 -10000 -10000 10000 -10000 -10000 10000\n",
    "1\n0 0 10000 1 5000 -3 5000 7\n",
    "4\n1 1 3 3 3 3 5 0\n-5 2 5 2 0 2 0 9\n0 0 3 7 0 0 -2 4\n7 -3 -7 3 -1 -9998 1 9999\n",
    "1\n-9999 10000 10000 -9999 1 1 0 0\n",
]
