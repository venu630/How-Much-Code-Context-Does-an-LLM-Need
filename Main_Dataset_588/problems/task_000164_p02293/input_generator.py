import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "3\n0 0 3 0 0 2 3 2\n0 0 3 0 1 1 1 4\n0 0 3 0 1 1 2 2\n",
    "1\n0 0 1 0 0 0 1 0\n",
    "1\n-10000 -10000 10000 10000 -10000 10000 10000 -10000\n",
    "1\n-10000 -10000 10000 9999 -10000 -9999 10000 10000\n",
    "2\n10000 10000 -10000 -10000 0 0 1 1\n0 0 0 1 5 5 -5 5\n",
    "4\n0 0 1 1 0 0 2 2\n0 0 1 2 0 0 -2 1\n0 0 1 2 0 0 2 1\n3 4 3 5 7 8 7 -9\n",
    "1\n0 0 9999 10000 0 0 -10000 9999\n",
    "1\n0 0 9999 10000 0 0 -10000 9998\n",
]


@st.composite
def _query(draw):
    kind = draw(st.sampled_from(["par", "orth", "same", "rand", "near"]))
    if kind == "rand":
        v = st.integers(-10000, 10000)
        x0, y0, x1, y1, x2, y2, x3, y3 = [draw(v) for _ in range(8)]
        if (x0, y0) == (x1, y1):
            x1 = x0 + 1 if x0 < 10000 else x0 - 1
        if (x2, y2) == (x3, y3):
            y3 = y2 + 1 if y2 < 10000 else y2 - 1
        return (x0, y0, x1, y1, x2, y2, x3, y3)
    a = draw(st.integers(-100, 100))
    b = draw(st.integers(-100, 100))
    if a == 0 and b == 0:
        a = 1
    nz = st.integers(-50, 50).filter(lambda k: k != 0)
    k1 = draw(nz)
    k2 = draw(nz)
    pc = st.integers(-5000, 5000)
    x0, y0 = draw(pc), draw(pc)
    x1, y1 = x0 + k1 * a, y0 + k1 * b
    if kind == "same":
        k3 = draw(st.integers(-50, 50))
        x2, y2 = x0 + k3 * a, y0 + k3 * b
    else:
        x2, y2 = draw(pc), draw(pc)
    if kind in ("par", "same"):
        dx, dy = k2 * a, k2 * b
    elif kind == "orth":
        dx, dy = -k2 * b, k2 * a
    else:  # near: slight perturbation of parallel or orthogonal
        if draw(st.booleans()):
            dx, dy = k2 * a, k2 * b
        else:
            dx, dy = -k2 * b, k2 * a
        dx += draw(st.sampled_from([-1, 1]))
        if dx == 0 and dy == 0:
            dx = 1
    x3, y3 = x2 + dx, y2 + dy
    return (x0, y0, x1, y1, x2, y2, x3, y3)


@st.composite
def _input(draw):
    q = draw(st.one_of(st.integers(1, 5), st.integers(1, 60), st.integers(100, 250)))
    qs = [draw(_query()) for _ in range(q)]
    lines = [str(q)] + [" ".join(map(str, t)) for t in qs]
    return "\n".join(lines) + "\n"


def inputs():
    return _input()
