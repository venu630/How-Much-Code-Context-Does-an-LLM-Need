import math
import hypothesis.strategies as st

LIM = 10000

EXAMPLES = [
    "0 0 2\n2 0 2\n",
    "0 0 2\n0 3 1\n",
    "0 0 1\n1 0 1\n",
    "0 0 5\n3 4 5\n",
    "0 0 10\n3 4 5\n",
    "-10000 -10000 10000\n10000 -10000 10000\n",
    "10000 10000 10000\n-10000 10000 10000\n",
    "0 0 10000\n0 1 9999\n",
    "5 5 3\n5 2 6\n",
    "-3 7 4\n2 7 2\n",
]

PYTH = [(1, 0), (0, 1), (3, 4), (4, 3), (5, 12), (12, 5), (8, 15), (15, 8), (7, 24), (24, 7)]


def _in(v):
    return -LIM <= v <= LIM


@st.composite
def _general(draw):
    near = draw(st.booleans())
    x1 = draw(st.integers(-LIM, LIM))
    y1 = draw(st.integers(-LIM, LIM))
    if near:
        dx = draw(st.integers(-20, 20))
        dy = draw(st.integers(-20, 20))
    else:
        dx = draw(st.integers(-20000, 20000))
        dy = draw(st.integers(-20000, 20000))
    x2, y2 = x1 + dx, y1 + dy
    if not (_in(x2) and _in(y2)):
        x2, y2 = x1 - dx, y1 - dy
    if not (_in(x2) and _in(y2)) or (dx == 0 and dy == 0):
        x1, y1, x2, y2 = 0, 0, 2, 0
        dx, dy = 2, 0
    d2 = dx * dx + dy * dy
    if d2 > 20000 * 20000:
        # scale down
        x1, y1, x2, y2 = 0, 0, 3, 4
        d2 = 25
    s = math.isqrt(d2)
    need = s if s * s == d2 else s + 1
    rlo = max(1, need - LIM, (need - s + 1) // 2)
    r1 = draw(st.integers(rlo, LIM))
    lo = max(1, r1 - s, need - r1)
    hi = min(LIM, r1 + s)
    if lo > hi:
        r1 = LIM
        lo = max(1, r1 - s, need - r1)
        hi = min(LIM, r1 + s)
    r2 = draw(st.integers(lo, hi))
    if draw(st.booleans()):
        x1, y1, r1, x2, y2, r2 = x2, y2, r2, x1, y1, r1
    return f"{x1} {y1} {r1}\n{x2} {y2} {r2}\n"


@st.composite
def _tangent(draw):
    a, b = draw(st.sampled_from(PYTH))
    k = draw(st.integers(1, 400))
    sx = draw(st.sampled_from([1, -1]))
    sy = draw(st.sampled_from([1, -1]))
    dx, dy = sx * a * k, sy * b * k
    d = int(round(math.hypot(a, b))) * k
    x1 = draw(st.integers(-LIM, LIM))
    y1 = draw(st.integers(-LIM, LIM))
    x2, y2 = x1 + dx, y1 + dy
    if not (_in(x2) and _in(y2)):
        x2, y2 = x1 - dx, y1 - dy
    if not (_in(x2) and _in(y2)):
        x1, y1 = 0, 0
        x2, y2 = dx, dy
    external = draw(st.booleans())
    if external and d >= 2 and d - 1 <= 2 * LIM:
        r1 = draw(st.integers(max(1, d - LIM), min(LIM, d - 1)))
        r2 = d - r1
    else:
        if d >= LIM:
            r1, r2 = 0, 0
            # fall back to external
            r1 = max(1, d - LIM)
            r1 = min(r1, LIM)
            r2 = d - r1
            if r2 < 1 or r2 > LIM:
                return "0 0 2\n0 3 1\n"
        else:
            r1 = draw(st.integers(1, LIM - d))
            r2 = r1 + d
            if draw(st.booleans()):
                r1, r2 = r2, r1
    return f"{x1} {y1} {r1}\n{x2} {y2} {r2}\n"


def inputs():
    return st.one_of(_general(), _general(), _tangent())
