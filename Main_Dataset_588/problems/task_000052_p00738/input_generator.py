import math
import itertools
from hypothesis import strategies as st


def _kosa1(a1, a2, b1, b2):
    x1, y1 = a1
    x2, y2 = a2
    x3, y3 = b1
    x4, y4 = b2
    tc = (x1 - x2) * (y3 - y1) + (y1 - y2) * (x1 - x3)
    td = (x1 - x2) * (y4 - y1) + (y1 - y2) * (x1 - x4)
    return tc * td < 0


def _kosa(a1, a2, b1, b2):
    return _kosa1(a1, a2, b1, b2) and _kosa1(b1, b2, a1, a2)


def _ky(p1, p2):
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])


def _d3(p1, p2, p3):
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3
    ax = x2 - x1
    ay = y2 - y1
    bx = x3 - x1
    by = y3 - y1
    r = (ax * bx + ay * by) / (ax * ax + ay * ay)
    if r <= 0:
        return _ky(p1, p3)
    if r >= 1:
        return _ky(p2, p3)
    return _ky((x1 + r * ax, y1 + r * ay), p3)


def _ref_value(sp, ep, blocks):
    td = {}
    for x1, y1, x2, y2, h in blocks:
        ps = [(x1, y1), (x1, y2), (x2, y1), (x2, y2)]
        cur = td.get(h, float('inf'))
        for p1, p2 in itertools.combinations(ps, 2):
            if _kosa(sp, ep, p1, p2):
                return 0.0
            for p in (sp, ep):
                cur = min(cur, _d3(p1, p2, p))
        for p in ps:
            cur = min(cur, _d3(sp, ep, p))
        td[h] = cur
    r = float('inf')
    for h, k in td.items():
        if k < h:
            r = min(r, k)
        else:
            r = min(r, (h * h + k * k) / h / 2.0)
    return r


def _ok(ds):
    sp, ep, blocks = ds
    return _ref_value(sp, ep, blocks) <= 999.0


def _clamp(v):
    return max(-10000, min(10000, v))


@st.composite
def _block(draw, sp, ep, R):
    mode = draw(st.sampled_from(["near", "near", "random", "cross"]))
    if mode == "random":
        a = draw(st.integers(-R, R))
        b = draw(st.integers(-R, R))
        c = draw(st.integers(-R, R))
        d = draw(st.integers(-R, R))
        if a == b:
            b = a + 1 if a < 10000 else a - 1
        if c == d:
            d = c + 1 if c < 10000 else c - 1
        x1, x2 = sorted((a, b))
        y1, y2 = sorted((c, d))
    else:
        t = draw(st.integers(0, 100))
        px = sp[0] + (ep[0] - sp[0]) * t // 100
        py = sp[1] + (ep[1] - sp[1]) * t // 100
        off = max(2, min(R // 2, 300))
        size = max(1, min(R // 3, 200))
        if mode == "near":
            ox = draw(st.integers(-off, off))
            oy = draw(st.integers(-off, off))
        else:
            ox = draw(st.integers(-1, 1))
            oy = draw(st.integers(-1, 1))
        cx = px + ox
        cy = py + oy
        w1 = draw(st.integers(0, size))
        w2 = draw(st.integers(1, size))
        h1 = draw(st.integers(0, size))
        h2 = draw(st.integers(1, size))
        x1 = _clamp(cx - w1)
        x2 = _clamp(cx + w2)
        y1 = _clamp(cy - h1)
        y2 = _clamp(cy + h2)
        if x1 >= x2:
            x1, x2 = 9999, 10000
        if y1 >= y2:
            y1, y2 = 9999, 10000
    h = draw(st.one_of(st.integers(1, 20), st.integers(1, 1000)))
    return (x1, y1, x2, y2, h)


@st.composite
def _dataset(draw):
    R = draw(st.sampled_from([30, 800, 10000]))
    sx = draw(st.integers(-R, R))
    sy = draw(st.integers(-R, R))
    ex = draw(st.integers(-R, R))
    ey = draw(st.integers(-R, R))
    if draw(st.booleans()):
        if draw(st.booleans()):
            ey = sy
        else:
            ex = sx
    if (sx, sy) == (ex, ey):
        ex = sx + 1 if sx < 10000 else sx - 1
    sp, ep = (sx, sy), (ex, ey)
    n = draw(st.one_of(st.integers(1, 4), st.integers(1, 50)))
    blocks = [draw(_block(sp, ep, R)) for _ in range(n)]
    return (sp, ep, blocks)


def _fmt(ds):
    sp, ep, blocks = ds
    lines = [str(len(blocks)), "%d %d %d %d" % (sp[0], sp[1], ep[0], ep[1])]
    for b in blocks:
        lines.append("%d %d %d %d %d" % b)
    return "\n".join(lines)


@st.composite
def _input(draw):
    k = draw(st.integers(1, 3))
    dss = [draw(_dataset().filter(_ok)) for _ in range(k)]
    return "\n".join(_fmt(d) for d in dss) + "\n0\n"


def inputs():
    return _input()


EXAMPLES = [
    "2\n-40 -40 100 30\n-100 -100 -50 -30 1\n30 -70 90 -30 10\n2\n-4 -4 10 3\n-10 -10 -5 -3 1\n3 -7 9 -3 1\n2\n-40 -40 100 30\n-100 -100 -50 -30 3\n30 -70 90 -30 10\n2\n-400 -400 1000 300\n-800 -800 -500 -300 7\n300 -700 900 -300 20\n3\n20 70 150 70\n0 0 50 50 4\n40 100 60 120 8\n130 80 200 200 1\n3\n20 70 150 70\n0 0 50 50 4\n40 100 60 120 10\n130 80 200 200 1\n3\n20 70 150 70\n0 0 50 50 10\n40 100 60 120 10\n130 80 200 200 3\n1\n2 4 8 8\n0 0 10 10 1\n1\n1 4 9 9\n2 2 7 7 1\n0\n",
    "1\n0 0 10 0\n0 5 10 10 1\n0\n",
    "1\n0 0 10 0\n2 -3 5 3 4\n0\n",
    "1\n0 0 10 0\n0 0 10 10 1\n0\n",
    "1\n-10000 -10000 10000 10000\n100 -100 200 -50 500\n0\n",
    "2\n0 0 1 0\n5 5 6 6 1000\n-3 -3 -2 -2 1000\n0\n",
    "3\n-50 0 50 0\n-10 1 10 3 2\n-10 1 10 3 2\n20 -5 30 -1 2\n1\n0 0 0 1\n-1 -1 1 2 1\n0\n",
    "1\n9999 9999 10000 10000\n-10000 -10000 9998 9998 1000\n0\n",
]
