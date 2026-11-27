import hypothesis.strategies as st

SAMPLE = """2
4 1 0 0 1 0 1 1 0 1
4 2 2 2 3 2 3 3 2 3
60 45
-1 -1 4 4
4
4 1 0 0 3 1 1 2 0 1
3 2 10 7 8 2 12 4
6 8 7 12 8 13 9 15 10 19 11 24 10 25
5 4 16 2 16 4 12 8 14 2 15 0
167 38
3 3 15 21
12
4 3 -8 -3 -9 -3 -9 -5 -8 -6
4 5 -4 -5 -7 -5 -7 -6 -5 -6
4 2 -4 1 -5 1 -5 -4 -4 -4
4 1 -1 1 -2 1 -2 -4 -1 -3
4 2 2 3 -1 3 -2 2 3 2
4 1 3 1 2 1 2 -3 3 -4
4 7 1 0 0 0 0 -1 1 -1
4 4 9 5 7 5 7 4 10 4
4 3 6 5 5 4 5 0 6 0
4 5 8 -1 5 -1 6 -2 8 -2
4 1 10 0 9 0 9 -2 10 -1
4 6 10 2 8 2 8 1 10 1
131 78
-10 10 10 -10
0
"""

_DODEC = "12 7 3 0 5 0 7 1 8 3 8 5 7 7 5 8 3 8 1 7 0 5 0 3 1 1"
_DODEC2 = "12 300 23 0 25 0 27 1 28 3 28 5 27 7 25 8 23 8 21 7 20 5 20 3 21 1"

EXAMPLES = [
    SAMPLE,
    "1\n3 1 0 0 2 0 0 2\n0 45\n-1 -1 5 5\n0\n",
    "2\n3 10 0 0 2 0 0 2\n3 5 10 10 12 10 10 12\n90 30\n-5 -5 20 20\n0\n",
    "3\n4 1000 0 0 10 0 10 10 0 10\n4 1000 100 0 110 0 110 10 100 10\n4 1000 -100 0 -90 0 -90 10 -100 10\n0 1\n-1000 -1000 1000 1000\n0\n",
    "2\n" + _DODEC + "\n" + _DODEC2 + "\n359 89\n-1 -1 30 10\n0\n",
    "2\n" + _DODEC + "\n" + _DODEC2 + "\n180 10\n40 4 -10 4\n"
    "2\n4 3 0 0 1 0 1 1 0 1\n4 3 5 0 6 0 6 1 5 1\n270 60\n-1 0 7 1\n0\n",
    "4\n4 50 0 0 5 0 5 5 0 5\n4 50 10 0 15 0 15 5 10 5\n4 50 0 10 5 10 5 15 0 15\n4 50 10 10 15 10 15 15 10 15\n45 20\n-1 -1 16 16\n0\n",
]


def _hull(pts):
    pts = sorted(set(pts))
    if len(pts) < 3:
        return pts

    def cr(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower = []
    for p in pts:
        while len(lower) >= 2 and cr(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and cr(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


@st.composite
def _dataset(draw):
    s = draw(st.sampled_from([4, 5, 8, 10, 20, 50]))
    k = draw(st.integers(2, 6))
    maxoff = 1000 - k * s
    ox = draw(st.integers(-1000, maxoff))
    oy = draw(st.integers(-1000, maxoff))
    cells = [(a, b) for a in range(k) for b in range(k)]
    n = draw(st.integers(1, min(len(cells), 15)))
    chosen = draw(st.permutations(cells))[:n]
    lines = [str(n)]
    for (a, b) in chosen:
        cx = ox + a * s
        cy = oy + b * s
        m = draw(st.integers(3, 12))
        pts = draw(st.lists(
            st.tuples(st.integers(cx + 1, cx + s - 1), st.integers(cy + 1, cy + s - 1)),
            min_size=m, max_size=m))
        hull = _hull(pts)
        if len(hull) < 3 or len(hull) > 12:
            hull = [(cx + 1, cy + 1), (cx + s - 1, cy + 1), (cx + 1, cy + s - 1)]
        h = draw(st.one_of(st.integers(1, 20), st.integers(1, 1000)))
        coords = " ".join("%d %d" % p for p in hull)
        lines.append("%d %d %s" % (len(hull), h, coords))
    theta = draw(st.integers(0, 359))
    phi = draw(st.integers(1, 89))
    lines.append("%d %d" % (theta, phi))
    corners = [(a, b) for a in range(k + 1) for b in range(k + 1)]
    sc, tc = draw(st.permutations(corners))[:2]
    sx, sy = ox + sc[0] * s, oy + sc[1] * s
    tx, ty = ox + tc[0] * s, oy + tc[1] * s
    lines.append("%d %d %d %d" % (sx, sy, tx, ty))
    return "\n".join(lines) + "\n"


@st.composite
def _all(draw):
    d = draw(st.integers(1, 3))
    parts = [draw(_dataset()) for _ in range(d)]
    return "".join(parts) + "0\n"


def inputs():
    return _all()
