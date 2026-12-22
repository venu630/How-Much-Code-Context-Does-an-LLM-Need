import math
import string
import itertools
from hypothesis import strategies as st


def _cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def _hull(points):
    pts = sorted(set(points))
    if len(pts) < 3:
        return pts
    lower = []
    for p in pts:
        while len(lower) >= 2 and _cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and _cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def _fmt(v, k):
    if k == 0:
        return "%d.0" % v
    s = "-" if v < 0 else ""
    a = abs(v)
    d = 10 ** k
    return "%s%d.%0*d" % (s, a // d, k, a % d)


def _render(hull, k, rot):
    n = len(hull)
    rot %= n
    h = hull[rot:] + hull[:rot]
    lines = [str(n)] + ["%s %s" % (_fmt(x, k), _fmt(y, k)) for x, y in h]
    return "\n".join(lines) + "\n"


@st.composite
def _poly(draw):
    k = draw(st.integers(0, 6))
    scale = 10 ** k
    lim = 100 * scale
    mode = draw(st.integers(0, 2))
    pts = []
    if mode == 0:
        # random points, take hull
        m = draw(st.integers(3, 60))
        sub = draw(st.integers(1, lim))
        coord = st.integers(-sub, sub)
        pts = draw(st.lists(st.tuples(coord, coord), min_size=m, max_size=m))
    else:
        # points near a circle / ellipse
        m = draw(st.integers(3, 200))
        R = draw(st.floats(0.01, 1.0)) * lim
        ry = R * draw(st.floats(0.05, 1.0)) if mode == 2 else R
        cx = draw(st.floats(-1.0, 1.0)) * (lim - R)
        cy = draw(st.floats(-1.0, 1.0)) * (lim - ry)
        angs = draw(st.lists(st.integers(0, 359999), min_size=m, max_size=m, unique=True))
        for a in angs:
            t = a / 360000.0 * 2 * math.pi
            x = int(round(cx + R * math.cos(t)))
            y = int(round(cy + ry * math.sin(t)))
            x = max(-lim, min(lim, x))
            y = max(-lim, min(lim, y))
            pts.append((x, y))
    hull = _hull(pts)
    if len(hull) < 3:
        hull = [(0, 0), (scale, 0), (0, scale)]
    rot = draw(st.integers(0, len(hull) - 1))
    return _render(hull, k, rot)


def inputs():
    return _poly()


EXAMPLES = [
    "3\n0.0 0.0\n4.0 0.0\n2.0 2.0\n",
    "4\n0.0 0.0\n1.0 0.0\n1.0 1.0\n0.0 1.0\n",
    "4\n-100.0 -100.0\n100.0 -100.0\n100.0 100.0\n-100.0 100.0\n",
    "3\n-100.000000 -100.000000\n100.000000 -99.999999\n-99.999999 100.000000\n",
    "3\n0.000000 0.000000\n0.000001 0.000000\n0.000000 0.000001\n",
    "3\n-100.0 0.0\n100.0 -0.000001\n100.0 0.000001\n",
    "21\n" + "".join("%d.0 %d.0\n" % (i, i * i - 100) for i in range(-10, 11)),
    "6\n1.5 0.0\n0.75 1.299038\n-0.75 1.299038\n-1.5 0.0\n-0.75 -1.299038\n0.75 -1.299038\n",
    "5\n10.0 10.0\n-10.0 10.0\n-20.0 0.0\n0.0 -30.0\n20.0 0.0\n",
]
