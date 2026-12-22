import math
import string
import itertools
from hypothesis import strategies as st

LIM = 10000


def _fmt(p0, p1, qs):
    lines = ["%d %d %d %d" % (p0[0], p0[1], p1[0], p1[1]), str(len(qs))]
    for x, y in qs:
        lines.append("%d %d" % (x, y))
    return "\n".join(lines) + "\n"


def _trange(a, s):
    # t such that -LIM <= a + t*s <= LIM
    if s == 0:
        return (-10**9, 10**9)
    lo = -LIM - a
    hi = LIM - a
    if s > 0:
        return (-((-lo) // s), hi // s)
    else:
        s2 = -s
        # -LIM <= a - t*s2 <= LIM  -> (a-LIM)/s2 <= t <= (a+LIM)/s2
        return (-((-(a - LIM)) // s2), (a + LIM) // s2)


@st.composite
def _gen(draw):
    small = draw(st.booleans())
    R = draw(st.sampled_from([3, 10, 100])) if small else LIM
    coord = st.integers(-R, R)
    p0 = (draw(coord), draw(coord))
    p1 = (draw(coord), draw(coord))
    if p0 == p1:
        p1 = (p0[0] + 1 if p0[0] < LIM else p0[0] - 1, p0[1])
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    g = math.gcd(abs(dx), abs(dy))
    sx, sy = dx // g, dy // g
    lx, hx = _trange(p0[0], sx)
    ly, hy = _trange(p0[1], sy)
    tlo, thi = max(lx, ly), min(hx, hy)
    q = draw(st.integers(1, draw(st.sampled_from([5, 30, 200]))))
    qs = []
    for _ in range(q):
        kind = draw(st.integers(0, 5))
        if kind <= 1:
            qs.append((draw(coord), draw(coord)))
        else:
            if kind == 2 and tlo < 0:
                t = draw(st.integers(tlo, -1))
            elif kind == 3:
                t = draw(st.integers(0, g))
            elif kind == 4 and thi > g:
                t = draw(st.integers(g + 1, thi))
            else:
                t = draw(st.integers(tlo, thi))
            qs.append((p0[0] + t * sx, p0[1] + t * sy))
    return _fmt(p0, p1, qs)


def inputs():
    return _gen()


EXAMPLES = [
    "0 0 2 0\n2\n-1 1\n-1 -1\n",
    "0 0 2 0\n3\n-1 0\n0 0\n3 0\n",
    "0 0 2 0\n5\n2 0\n1 0\n4 0\n-5 0\n1 1\n",
    "-10000 -10000 10000 10000\n6\n0 0\n10000 10000\n-10000 -10000\n-10000 10000\n10000 -10000\n5000 5000\n",
    "3 3 3 5\n6\n3 4\n3 2\n3 6\n3 3\n2 4\n4 4\n",
    "1 1 4 7\n5\n7 13\n-2 -5\n2 3\n3 5\n0 0\n",
    "0 0 1 0\n1\n0 0\n",
    "10000 10000 -10000 -10000\n4\n10000 -10000\n0 0\n9999 9999\n-10000 10000\n",
]
