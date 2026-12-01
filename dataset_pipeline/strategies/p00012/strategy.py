import math
import string
import itertools
from hypothesis import strategies as st

SCALE = 100
MIN_D = 0.01


def _line_dist(ax, ay, bx, by, px, py):
    dx, dy = bx - ax, by - ay
    L = math.hypot(dx, dy)
    if L == 0:
        return 0.0
    return abs(dx * (py - ay) - dy * (px - ax)) / L


def _valid_tri(t):
    x1, y1, x2, y2, x3, y3 = [v / SCALE for v in t]
    pts = [(x1, y1), (x2, y2), (x3, y3)]
    for i in range(3):
        a = pts[i]
        b = pts[(i + 1) % 3]
        c = pts[(i + 2) % 3]
        if math.hypot(a[0] - b[0], a[1] - b[1]) < 1.0:
            return False
        if _line_dist(a[0], a[1], b[0], b[1], c[0], c[1]) < 0.05:
            return False
    return True


def _valid_p(t, px, py):
    x1, y1, x2, y2, x3, y3 = [v / SCALE for v in t]
    px /= SCALE
    py /= SCALE
    pts = [(x1, y1), (x2, y2), (x3, y3)]
    for i in range(3):
        a = pts[i]
        b = pts[(i + 1) % 3]
        if _line_dist(a[0], a[1], b[0], b[1], px, py) < MIN_D:
            return False
    return True


coord = st.integers(-100 * SCALE, 100 * SCALE)
small_coord = st.integers(-5 * SCALE, 5 * SCALE)


@st.composite
def triangle(draw):
    c = draw(st.sampled_from([coord, small_coord]))
    return draw(st.tuples(c, c, c, c, c, c).filter(_valid_tri))


@st.composite
def dataset(draw):
    t = draw(triangle())
    mode = draw(st.integers(0, 2))
    if mode == 0:
        w = draw(st.tuples(st.integers(1, 1000), st.integers(1, 1000), st.integers(1, 1000)))
        s = sum(w)
        px = round((w[0] * t[0] + w[1] * t[2] + w[2] * t[4]) / s)
        py = round((w[0] * t[1] + w[1] * t[3] + w[2] * t[5]) / s)
        if not _valid_p(t, px, py):
            px, py = draw(st.tuples(coord, coord).filter(lambda p: _valid_p(t, p[0], p[1])))
    else:
        c = coord if mode == 1 else small_coord
        px, py = draw(st.tuples(c, c).filter(lambda p: _valid_p(t, p[0], p[1])))
    return list(t) + [px, py]


@st.composite
def boundary_dataset(draw):
    kind = draw(st.integers(0, 1))
    if kind == 0:
        # P exactly on a vertex
        t = draw(triangle())
        k = draw(st.integers(0, 2))
        return list(t) + [t[2 * k], t[2 * k + 1]]
    # P on an axis-aligned side (exact arithmetic)
    x0 = draw(st.integers(-90, 80))
    y0 = draw(st.integers(-90, 80))
    L = draw(st.integers(2, 10))
    h = draw(st.integers(1, 10))
    m = draw(st.integers(1, L - 1))
    vertical = draw(st.booleans())
    if vertical:
        t = [x0, y0, x0, y0 + L, x0 + h, y0]
        p = [x0, y0 + m]
    else:
        t = [x0, y0, x0 + L, y0, x0, y0 + h]
        p = [x0 + m, y0]
    return [v * SCALE for v in t + p]


def _fmt(v, style):
    x = v / SCALE
    if style == 0:
        return "{:.2f}".format(x)
    if style == 1:
        return "{:.1f}".format(x) if v % 10 == 0 else "{:.2f}".format(x)
    return "{:g}".format(x)


@st.composite
def _inputs(draw):
    ds = draw(st.lists(dataset(), min_size=0, max_size=30))
    bs = draw(st.lists(boundary_dataset(), min_size=1, max_size=3))
    allds = ds + bs
    order = draw(st.permutations(list(range(len(allds)))))
    allds = [allds[i] for i in order]
    style = draw(st.integers(0, 2))
    lines = [" ".join(_fmt(v, style) for v in d) for d in allds]
    return "\n".join(lines) + "\n"


def inputs():
    return _inputs()


EXAMPLES = [
    "0.0 0.0 2.0 0.0 2.0 2.0 1.5 0.5\n0.0 0.0 1.0 4.0 5.0 3.0 -1.0 3.0\n0.0 0.0 2.0 0.0 2.0 2.0 2.0 2.0\n",
    "0.0 0.0 1.0 0.0 0.0 1.0 0.001 0.001\n0.0 0.0 2.0 0.0 0.0 2.0 1.0 0.0\n",
    "0.0 0.0 0.0 1.0 1.0 0.0 0.3 0.3\n0.0 0.0 0.0 1.0 1.0 0.0 0.0 0.0\n",
    "-100.0 -100.0 100.0 -100.0 0.0 100.0 0.0 0.0\n-100.0 -100.0 100.0 -100.0 0.0 100.0 100.0 100.0\n-100.0 -100.0 100.0 -100.0 0.0 100.0 0.0 -100.0\n",
    "-100.0 100.0 100.0 100.0 -100.0 -100.0 99.0 -99.0\n-100.0 100.0 100.0 100.0 -100.0 -100.0 -100.0 0.0\n",
    "0.0 0.0 1.0 0.0 0.5 0.9 0.5 -0.001\n0.0 0.0 1.0 0.0 0.5 0.9 0.5 0.001\n0.0 0.0 1.0 0.0 0.5 0.9 0.5 0.9\n",
    "".join("{} 0.0 {} 10.0 {} 0.0 {} 1.0\n".format(i - 50, i - 49, i - 40, i - 45 + (0.5 if i % 2 else 20)) for i in range(99)) + "0.0 0.0 4.0 0.0 0.0 3.0 2.0 0.0\n",
    "3 4 -7 2 5 -9 0 0\n3 4 -7 2 5 -9 50 50\n3 4 -7 2 5 -9 3 4\n",
]
