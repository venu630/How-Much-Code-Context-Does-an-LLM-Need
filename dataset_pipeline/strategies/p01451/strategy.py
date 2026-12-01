import math
import string
import itertools
from hypothesis import strategies as st


EXAMPLES = [
    "2 2\n0 0\n1 1\n2 0\n2 -1\n",
    "2 3\n4 0\n0 0\n2 3\n2 -2\n3 1\n",
    "5 2\n-2 1\n1 2\n-1 3\n-1 5\n1 4\n0 4\n0 0\n",
    "3 3\n0 0\n10 0\n5 5\n4 -3\n6 3\n20 7\n",
    "4 4\n-4 16\n3 9\n-1 1\n2 4\n-3 9\n0 0\n1 1\n-2 4\n",
    "2 2\n-10000 -10000\n10000 10000\n-10000 10000\n10000 -10000\n",
    "2 2\n-10000 -10000\n10000 -10000\n-10000 10000\n10000 10000\n",
    "3 2\n0 0\n10 0\n5 -7\n5 -3\n5 3\n",
]


def _ok(pts, p):
    px, py = p
    for q in pts:
        if q == p:
            return False
    n = len(pts)
    for i in range(n):
        qx, qy = pts[i]
        for j in range(i + 1, n):
            rx, ry = pts[j]
            if (qx - rx) * (py - ry) - (qy - ry) * (px - rx) == 0:
                return False
    return True


def _format(pts, na):
    nb = len(pts) - na
    lines = ["%d %d" % (na, nb)]
    for x, y in pts:
        lines.append("%d %d" % (x, y))
    return "\n".join(lines) + "\n"


@st.composite
def _random_mode(draw):
    total = draw(st.integers(4, 30))
    R = draw(st.sampled_from([3, 6, 15, 100, 10000]))
    coord = st.integers(-R, R)
    pts = []
    for _ in range(total):
        for _attempt in range(25):
            p = (draw(coord), draw(coord))
            if _ok(pts, p):
                pts.append(p)
                break
    if len(pts) < 4:
        # fallback: parabola points
        pts = [(i, i * i) for i in range(-2, 2)]
    return pts


@st.composite
def _parabola_mode(draw):
    total = draw(st.integers(4, 200))
    idx = draw(st.lists(st.integers(-100, 100), min_size=total, max_size=total, unique=True))
    sx = draw(st.sampled_from([1, -1]))
    sy = draw(st.sampled_from([1, -1]))
    swap = draw(st.booleans())
    shift = draw(st.integers(-10000 + 0, 0)) if sy == 1 else draw(st.integers(0, 10000))
    pts = []
    for i in idx:
        x, y = sx * i, sy * i * i + shift
        y = max(-10000, min(10000, y))
        if swap:
            x, y = y, x
        pts.append((x, y))
    # clamping might break property; verify cheaply by rebuilding exact points without clamp if needed
    if any(abs(c) > 10000 for p in pts for c in p):
        pts = [(i, i * i) for i in idx]
    return pts


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        pts = draw(_parabola_mode())
        # ensure exact no-three-collinear: use unclamped parabola if shift made clamp
    else:
        pts = draw(_random_mode())
    pts = list(draw(st.permutations(pts)))
    n = len(pts)
    na = draw(st.integers(2, n - 2))
    return _format(pts, na)


@st.composite
def _safe_parabola(draw):
    total = draw(st.integers(4, 200))
    idx = draw(st.lists(st.integers(-100, 100), min_size=total, max_size=total, unique=True))
    sx = draw(st.sampled_from([1, -1]))
    sy = draw(st.sampled_from([1, -1]))
    swap = draw(st.booleans())
    pts = []
    for i in idx:
        x, y = sx * i, sy * i * i
        if swap:
            x, y = y, x
        pts.append((x, y))
    na = draw(st.integers(2, total - 2))
    return _format(pts, na)


@st.composite
def _gen_random(draw):
    pts = draw(_random_mode())
    pts = list(draw(st.permutations(pts)))
    na = draw(st.integers(2, len(pts) - 2))
    return _format(pts, na)


def inputs():
    return st.one_of(_gen_random(), _gen_random(), _safe_parabola())
