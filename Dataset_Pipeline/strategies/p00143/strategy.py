import math
import string
import itertools
from hypothesis import strategies as st

LO, HI = -1000, 1000

_OFFS = sorted(itertools.product(range(-2, 3), repeat=2), key=lambda d: abs(d[0]) + abs(d[1]))


def _cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def _on_seg(p, a, b):
    if _cross(a, b, p) != 0:
        return False
    return min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])


def _bad(p, tri):
    a, b, c = tri
    return _on_seg(p, a, b) or _on_seg(p, b, c) or _on_seg(p, c, a)


def _clamp(v):
    return max(LO, min(HI, v))


def _fix_point(p, tri):
    x, y = _clamp(p[0]), _clamp(p[1])
    for dx, dy in _OFFS:
        q = (x + dx, y + dy)
        if LO <= q[0] <= HI and LO <= q[1] <= HI and not _bad(q, tri):
            return q
    for dx in range(-10, 11):
        for dy in range(-10, 11):
            q = (x + dx, y + dy)
            if LO <= q[0] <= HI and LO <= q[1] <= HI and not _bad(q, tri):
                return q
    return (x, y)


def _fix_tri(p1, p2, p3):
    if p1 == p2:
        if p2[0] + 1 <= HI:
            p2 = (p2[0] + 1, p2[1])
        else:
            p2 = (p2[0] - 1, p2[1])
    for dx, dy in _OFFS:
        q = (p3[0] + dx, p3[1] + dy)
        if LO <= q[0] <= HI and LO <= q[1] <= HI and _cross(p1, p2, q) != 0:
            return (p1, p2, q)
    for dx in range(-10, 11):
        for dy in range(-10, 11):
            q = (p3[0] + dx, p3[1] + dy)
            if LO <= q[0] <= HI and LO <= q[1] <= HI and _cross(p1, p2, q) != 0:
                return (p1, p2, q)
    return ((0, 0), (10, 0), (0, 10))


@st.composite
def _triangle(draw):
    r = draw(st.sampled_from([10, 30, 100, 1000]))
    cx = draw(st.integers(-1000 + r, 1000 - r)) if r < 1000 else 0
    cy = draw(st.integers(-1000 + r, 1000 - r)) if r < 1000 else 0
    pts = []
    for _ in range(3):
        x = draw(st.integers(cx - r, cx + r))
        y = draw(st.integers(cy - r, cy + r))
        pts.append((x, y))
    return _fix_tri(*pts)


@st.composite
def _point(draw, tri):
    mode = draw(st.sampled_from(["ext", "ext", "inside", "inside", "near", "rand"]))
    if mode == "ext":
        i = draw(st.integers(0, 2))
        a, b = tri[i], tri[(i + 1) % 3]
        dx, dy = b[0] - a[0], b[1] - a[1]
        g = math.gcd(abs(dx), abs(dy))
        if g == 0:
            x = draw(st.integers(LO, HI))
            y = draw(st.integers(LO, HI))
            return _fix_point((x, y), tri)
        ux, uy = dx // g, dy // g
        back = draw(st.booleans())
        k = draw(st.integers(1, 20))
        t = -k if back else g + k
        p = (a[0] + t * ux, a[1] + t * uy)
        if LO <= p[0] <= HI and LO <= p[1] <= HI and not _bad(p, tri):
            return p
        return _fix_point(p, tri)
    if mode == "inside":
        w = [draw(st.integers(1, 10)) for _ in range(3)]
        s = sum(w)
        x = round(sum(w[j] * tri[j][0] for j in range(3)) / s)
        y = round(sum(w[j] * tri[j][1] for j in range(3)) / s)
        return _fix_point((x, y), tri)
    if mode == "near":
        xs = [p[0] for p in tri]
        ys = [p[1] for p in tri]
        x = draw(st.integers(_clamp(min(xs) - 5), _clamp(max(xs) + 5)))
        y = draw(st.integers(_clamp(min(ys) - 5), _clamp(max(ys) + 5)))
        return _fix_point((x, y), tri)
    x = draw(st.integers(LO, HI))
    y = draw(st.integers(LO, HI))
    return _fix_point((x, y), tri)


@st.composite
def _query(draw):
    tri = draw(_triangle())
    k = draw(_point(tri))
    s = draw(_point(tri))
    vals = [tri[0][0], tri[0][1], tri[1][0], tri[1][1], tri[2][0], tri[2][1], k[0], k[1], s[0], s[1]]
    return " ".join(map(str, vals))


@st.composite
def _input(draw):
    n = draw(st.integers(1, 60))
    qs = [draw(_query()) for _ in range(n)]
    return str(n) + "\n" + "\n".join(qs) + "\n"


def inputs():
    return _input()


EXAMPLES = [
    "5\n2 5 9 2 8 9 2 11 6 5\n2 5 9 2 8 9 2 11 12 6\n2 5 9 2 8 9 2 11 11 9\n14 1 25 7 17 12 17 9 20 5\n14 1 25 7 17 12 22 13 20 5\n",
    "1\n0 0 10 0 0 10 1 1 20 20\n",
    "4\n0 0 10 0 0 10 -5 0 1 1\n0 0 10 0 0 10 15 0 2 2\n0 0 10 0 0 10 0 -3 0 15\n0 0 10 0 0 10 -1 11 11 -1\n",
    "3\n-1000 -1000 1000 -1000 0 1000 0 0 1000 1000\n-1000 -1000 1000 1000 1000 -1000 -1000 1000 999 -999\n1000 1000 -1000 1000 -1000 -1000 0 1 -999 999\n",
    "2\n0 0 1 0 0 1 2 0 -1 0\n0 0 1 0 0 1 0 2 0 -1\n",
    "3\n0 0 0 10 10 0 1 1 2 2\n0 0 0 10 10 0 20 -10 -10 20\n0 0 0 10 10 0 -1 -1 3 3\n",
    "2\n0 0 1 0 0 1000 0 -5 1 -1\n0 0 1 0 0 1000 -1 0 0 1001\n",
    "2\n-3 -3 3 -3 0 3 -6 -3 6 -3\n-3 -3 3 -3 0 3 0 0 0 4\n",
]
