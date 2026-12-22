import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(pts):
    return str(len(pts)) + "\n" + "".join("%d %d\n" % (x, y) for x, y in pts)


def _orient(pts, o, sx, sy):
    res = []
    for x, y in pts:
        if o & 1:
            x, y = y, x
        if o & 2:
            x = -x
        if o & 4:
            y = -y
        res.append((x + sx, y + sy))
    return res


@st.composite
def _collinear(draw):
    n = draw(st.integers(2, 100))
    dx = draw(st.integers(-50, 50))
    dy = draw(st.integers(-50, 50))
    if dx == 0 and dy == 0:
        dx = 1
    g = math.gcd(abs(dx), abs(dy))
    dx //= g
    dy //= g
    x0 = draw(st.integers(-1000, 1000))
    y0 = draw(st.integers(-1000, 1000))
    T = (10**6 - 1000) // max(abs(dx), abs(dy))
    small = draw(st.booleans())
    if small:
        T = min(T, max(n, draw(st.integers(n, 300))))
    ts = draw(st.lists(st.integers(-T, T), min_size=n, max_size=n, unique=True))
    return [(x0 + t * dx, y0 + t * dy) for t in ts]


@st.composite
def _convex(draw, extra):
    if extra:
        n = draw(st.integers(4, 100))
        m = n - 1
    else:
        n = draw(st.integers(4, 100))
        m = n
    r = draw(st.integers(m, 999))
    xs = draw(st.lists(st.integers(-r, r), min_size=m, max_size=m, unique=True))
    pts = [(x, x * x) for x in xs]
    if extra:
        s = sorted(xs)
        xmin, xmax = s[0], s[-1]
        xm = draw(st.sampled_from(s[1:-1]))
        lim = (xm - xmin) * (xmax - xm)
        d = draw(st.integers(1, lim))
        pts.append((xm, xm * xm + d))
    o = draw(st.integers(0, 7))
    sx = draw(st.integers(-1000, 1000))
    sy = draw(st.integers(-1000, 1000))
    pts = _orient(pts, o, sx, sy)
    perm = draw(st.permutations(pts))
    return list(perm)


@st.composite
def _gen(draw):
    kind = draw(st.integers(0, 2))
    if kind == 0:
        pts = draw(_collinear())
    elif kind == 1:
        pts = draw(_convex(False))
    else:
        pts = draw(_convex(True))
    return _fmt(pts)


def inputs():
    return _gen()


EXAMPLES = [
    "2\n0 0\n1 1\n",
    "5\n0 0\n2 8\n4 5\n2 6\n3 10\n",
    "3\n0 0\n1 1\n2 2\n",
    "4\n0 0\n1 0\n1 1\n0 1\n",
    "4\n0 0\n10 0\n0 10\n2 3\n",
    "4\n0 0\n10 0\n0 10\n5 5\n",
    "5\n0 0\n3 -1\n5 2\n2 5\n-1 3\n",
    "2\n-1000000 -1000000\n1000000 1000000\n",
    _fmt([(x, x * x) for x in range(-50, 50)]),
    _fmt([(i * 10000 - 990000, -i * 10000 + 990000) for i in range(100)]),
]
