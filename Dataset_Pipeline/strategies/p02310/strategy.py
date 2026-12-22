# MASK_UNREACHABLE
import math
from hypothesis import strategies as st

EXAMPLES = [
    "0 0\n2 2 2\n",
    "-3 0\n2 2 2\n",
    "0 0\n5 0 1\n",
    "1000 1000\n0 0 1000\n",
    "-1000 -1000\n1000 1000 1000\n",
    "2 0\n0 0 1\n",
    "0 1001\n0 0 1000\n",
    "-7 3\n-5 -4 3\n",
    "0 0\n1 1 1\n",
    "100 0\n0 0 99\n",
]


def _fix(px, py, cx, cy, r):
    if (px - cx) ** 2 + (py - cy) ** 2 > r * r:
        return px, py
    return (1000 if cx <= 0 else -1000), (1000 if cy <= 0 else -1000)


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    coord = st.integers(-1000, 1000)
    if mode == 0:
        cx, cy = draw(coord), draw(coord)
        r = draw(st.integers(1, 1000))
        px, py = draw(coord), draw(coord)
    elif mode == 1:
        r = draw(st.integers(1, 300))
        cx, cy = draw(st.integers(-600, 600)), draw(st.integers(-600, 600))
        k = r + 5
        px = cx + draw(st.integers(-k, k))
        py = cy + draw(st.integers(-k, k))
    elif mode == 2:
        # nearly tangent: point just outside on axis
        r = draw(st.integers(1, 500))
        cx, cy = draw(st.integers(-400, 400)), draw(st.integers(-400, 400))
        d = draw(st.sampled_from([0, 1]))
        sgn = draw(st.sampled_from([-1, 1]))
        if d == 0:
            px, py = cx + sgn * (r + 1), cy
        else:
            px, py = cx, cy + sgn * (r + 1)
    else:
        r = draw(st.integers(1, 10))
        cx, cy = draw(st.integers(-20, 20)), draw(st.integers(-20, 20))
        px, py = draw(st.integers(-30, 30)), draw(st.integers(-30, 30))
    px, py = _fix(px, py, cx, cy, r)
    return "%d %d\n%d %d %d\n" % (px, py, cx, cy, r)


def inputs():
    return _gen()
