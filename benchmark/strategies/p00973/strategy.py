import math
import hypothesis.strategies as st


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


def _fmt(poly):
    lines = [str(len(poly))] + ["%d %d" % (x, y) for x, y in poly]
    return "\n".join(lines) + "\n"


@st.composite
def _polygon(draw):
    mode = draw(st.sampled_from(["random", "circle", "circle", "thin"]))
    hull = []
    if mode == "random":
        M = draw(st.sampled_from([3, 10, 1000, 100000]))
        ox = draw(st.integers(0, 100000 - M))
        oy = draw(st.integers(0, 100000 - M))
        pts = draw(st.lists(st.tuples(st.integers(0, M), st.integers(0, M)),
                            min_size=3, max_size=40))
        hull = [(x + ox, y + oy) for x, y in _hull(pts)]
    elif mode == "circle":
        r = draw(st.integers(5, 50000))
        cx = draw(st.integers(r, 100000 - r))
        cy = draw(st.integers(r, 100000 - r))
        angs = draw(st.lists(st.integers(0, 3599), min_size=3, max_size=40, unique=True))
        pts = []
        for a in angs:
            t = a * math.pi / 1800.0
            x = int(round(cx + r * math.cos(t)))
            y = int(round(cy + r * math.sin(t)))
            x = min(max(x, 0), 100000)
            y = min(max(y, 0), 100000)
            pts.append((x, y))
        hull = _hull(pts)
    else:
        W = draw(st.integers(10, 100000))
        H = draw(st.integers(1, 5))
        oy = draw(st.integers(0, 100000 - H))
        pts = draw(st.lists(st.tuples(st.integers(0, W), st.integers(0, H)),
                            min_size=3, max_size=20))
        hull = [(x, y + oy) for x, y in _hull(pts)]
    if len(hull) < 3:
        M = draw(st.integers(1, 100000))
        hull = [(0, 0), (M, 0), (0, M)]
    s = draw(st.integers(0, len(hull) - 1))
    hull = hull[s:] + hull[:s]
    return _fmt(hull)


def inputs():
    return _polygon()


EXAMPLES = [
    "4\n0 0\n10 0\n10 10\n0 10\n",
    "3\n0 0\n6 0\n3 10\n",
    "5\n0 0\n99999 20000\n100000 70000\n33344 63344\n1 50000\n",
    "6\n100 350\n101 349\n6400 3440\n6400 3441\n1200 7250\n1199 7249\n",
    "3\n0 0\n100000 0\n0 100000\n",
    "3\n0 0\n100000 1\n0 1\n",
    "4\n0 0\n100000 0\n100000 100000\n0 100000\n",
    "3\n5 5\n6 5\n5 6\n",
    "8\n3 0\n6 0\n9 3\n9 6\n6 9\n3 9\n0 6\n0 3\n",
    "5\n100000 50000\n50000 100000\n0 50000\n20000 10000\n80000 10000\n",
]
