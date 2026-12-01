import math
import string
import itertools
from hypothesis import strategies as st

LIM = 10000

EXAMPLES = [
    "3\n0 0 3 0 1 1 2 -1\n0 0 3 0 3 1 3 -1\n0 0 3 0 3 -2 5 0\n",
    "1\n0 0 1 0 2 0 3 0\n",
    "1\n0 0 2 0 1 0 3 0\n",
    "1\n-10000 -10000 10000 10000 -10000 10000 10000 -10000\n",
    "4\n0 0 1 1 1 1 2 0\n0 0 4 4 1 1 2 2\n0 0 1 0 0 1 1 1\n0 0 0 5 0 6 0 9\n",
    "2\n10000 10000 -10000 -10000 0 0 1 0\n-10000 0 10000 0 0 -10000 0 10000\n",
    "3\n0 0 5 5 5 5 10 10\n0 0 5 5 6 6 10 10\n3 7 -2 1 0 0 0 1\n",
]


def _coord(small):
    if small:
        return st.integers(-4, 4)
    return st.integers(-LIM, LIM)


@st.composite
def _point(draw, small):
    c = _coord(small)
    return (draw(c), draw(c))


@st.composite
def _seg(draw, small):
    a = draw(_point(small))
    b = draw(_point(small).filter(lambda p: p != a))
    return a, b


@st.composite
def _collinear_query(draw):
    # build points along a common line: base + k*dir
    bx = draw(st.integers(-100, 100))
    by = draw(st.integers(-100, 100))
    dx, dy = draw(st.sampled_from([(1, 0), (0, 1), (1, 1), (1, -1), (2, 3), (-3, 1), (5, 2)]))
    ks = draw(st.lists(st.integers(-20, 20), min_size=4, max_size=4))
    while ks[0] == ks[1]:
        ks[1] += 1
    while ks[2] == ks[3]:
        ks[3] += 1
    pts = [(bx + k * dx, by + k * dy) for k in ks]
    return pts


@st.composite
def _touch_query(draw):
    # endpoint of second segment lies on first segment
    a, b = draw(_seg(False))
    # choose lattice point on segment a-b
    g = math.gcd(abs(b[0] - a[0]), abs(b[1] - a[1]))
    t = draw(st.integers(0, g))
    sx = (b[0] - a[0]) // g
    sy = (b[1] - a[1]) // g
    p = (a[0] + t * sx, a[1] + t * sy)
    q = draw(_point(False).filter(lambda z: z != p))
    if draw(st.booleans()):
        return [a, b, p, q]
    return [p, q, a, b]


@st.composite
def _query(draw):
    kind = draw(st.integers(0, 4))
    if kind == 0:
        s1 = draw(_seg(False))
        s2 = draw(_seg(False))
        pts = [s1[0], s1[1], s2[0], s2[1]]
    elif kind == 1:
        s1 = draw(_seg(True))
        s2 = draw(_seg(True))
        pts = [s1[0], s1[1], s2[0], s2[1]]
    elif kind == 2:
        pts = draw(_collinear_query())
    elif kind == 3:
        pts = draw(_touch_query())
    else:
        s1 = draw(_seg(True))
        s2 = draw(_seg(False))
        pts = [s1[0], s1[1], s2[0], s2[1]]
    return " ".join(str(v) for p in pts for v in p)


@st.composite
def _input(draw):
    q = draw(st.integers(1, 200))
    lines = [draw(_query()) for _ in range(q)]
    return str(q) + "\n" + "\n".join(lines) + "\n"


def inputs():
    return _input()
