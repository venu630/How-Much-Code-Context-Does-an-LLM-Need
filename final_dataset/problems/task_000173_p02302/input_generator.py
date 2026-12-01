import math
import string
import itertools
from hypothesis import strategies as st

LIM = 10000


def _cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def _hull(pts):
    pts = sorted(set(pts))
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


def _clamp(v):
    return max(-LIM, min(LIM, v))


@st.composite
def _polygon(draw):
    mode = draw(st.integers(0, 2))
    if mode == 0:
        scale = draw(st.sampled_from([5, 20, 100, 1000, LIM]))
        k = draw(st.integers(3, 30))
        pts = draw(st.lists(st.tuples(st.integers(-scale, scale), st.integers(-scale, scale)),
                            min_size=k, max_size=k))
    elif mode == 1:
        R = draw(st.integers(3, LIM))
        cx = draw(st.integers(-LIM, LIM))
        cy = draw(st.integers(-LIM, LIM))
        k = draw(st.integers(3, 80))
        angs = draw(st.lists(st.integers(0, 359999), min_size=k, max_size=k))
        pts = []
        for a in angs:
            th = a / 360000.0 * 2 * math.pi
            pts.append((_clamp(int(round(cx + R * math.cos(th)))),
                        _clamp(int(round(cy + R * math.sin(th))))))
    else:
        # axis-aligned rectangle (good for collinear insertion)
        x1 = draw(st.integers(-LIM, LIM - 1))
        x2 = draw(st.integers(x1 + 1, LIM))
        y1 = draw(st.integers(-LIM, LIM - 1))
        y2 = draw(st.integers(y1 + 1, LIM))
        pts = [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]
    h = _hull(pts)
    if len(h) < 3:
        h = [(0, 0), (10, 0), (0, 10)]
    # optionally insert collinear points
    if draw(st.booleans()):
        res = []
        m = len(h)
        for i in range(m):
            a = h[i]
            b = h[(i + 1) % m]
            res.append(a)
            dx, dy = b[0] - a[0], b[1] - a[1]
            g = math.gcd(abs(dx), abs(dy))
            if g > 1 and len(res) + (m - i) < 100 and draw(st.booleans()):
                t = draw(st.integers(1, g - 1))
                res.append((a[0] + dx // g * t, a[1] + dy // g * t))
        h = res
    h = h[:100] if len(h) <= 100 else h
    if len(h) > 100:
        h = _hull(h)[:100]
    rot = draw(st.integers(0, len(h) - 1))
    h = h[rot:] + h[:rot]
    return h


@st.composite
def _query(draw, poly):
    n = len(poly)
    cx = sum(p[0] for p in poly) // n
    cy = sum(p[1] for p in poly) // n

    def pick():
        c = draw(st.integers(0, 3))
        if c == 0:
            return poly[draw(st.integers(0, n - 1))]
        if c == 1:
            return (cx, cy)
        if c == 2:
            p = poly[draw(st.integers(0, n - 1))]
            return (_clamp(p[0] + draw(st.integers(-3, 3))), _clamp(p[1] + draw(st.integers(-3, 3))))
        return (draw(st.integers(-LIM, LIM)), draw(st.integers(-LIM, LIM)))

    a = pick()
    b = pick()
    if a == b:
        b = (a[0] + 1, a[1]) if a[0] < LIM else (a[0] - 1, a[1])
    return "%d %d %d %d" % (a[0], a[1], b[0], b[1])


@st.composite
def _input(draw):
    poly = draw(_polygon())
    q = draw(st.integers(1, 20))
    qs = [draw(_query(poly)) for _ in range(q)]
    lines = [str(len(poly))] + ["%d %d" % p for p in poly] + [str(q)] + qs
    return "\n".join(lines) + "\n"


def inputs():
    return _input()


EXAMPLES = [
    "4\n1 1\n4 1\n4 3\n1 3\n2\n2 0 2 4\n2 4 2 0\n",
    "3\n0 0\n10 0\n0 10\n3\n0 0 10 10\n-5 5 15 5\n5 -100 5 100\n",
    "8\n0 0\n5 0\n10 0\n10 5\n10 10\n5 10\n0 10\n0 5\n4\n0 0 10 0\n10 0 0 0\n5 0 5 10\n0 5 10 5\n",
    "4\n-10000 -10000\n10000 -10000\n10000 10000\n-10000 10000\n3\n-10000 10000 10000 -10000\n-9999 -10000 10000 9999\n10000 -10000 -10000 10000\n",
    "3\n0 0\n4 0\n0 3\n2\n100 100 200 100\n200 100 100 100\n",
    "6\n2 0\n4 1\n4 3\n2 4\n0 3\n0 1\n5\n2 0 2 4\n0 1 4 3\n4 1 0 3\n-3 2 7 2\n1 -5 3 9\n",
    "3\n-10000 -10000\n10000 -9999\n-9999 10000\n2\n0 0 1 1\n-10000 -10000 -9999 10000\n",
]
