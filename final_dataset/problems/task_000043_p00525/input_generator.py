import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "10 10 5\n6 0 6 7\n0 6 7 6\n2 3 9 3\n2 3 2 10\n1 9 8 9\n",
    "13 7 28\n1 1 4 1\n1 1 1 3\n2 2 3 2\n2 2 2 3\n1 3 2 3\n3 2 3 6\n4 1 4 6\n3 6 4 6\n5 1 8 1\n5 1 5 6\n6 2 7 2\n6 2 6 5\n7 2 7 5\n6 5 7 5\n8 1 8 6\n5 6 8 6\n9 1 12 1\n9 1 9 2\n9 2 10 2\n12 1 12 2\n11 2 12 2\n10 2 10 5\n9 5 10 5\n9 5 9 6\n11 2 11 5\n11 5 12 5\n12 5 12 6\n9 6 12 6\n",
    "2 1 1\n1 0 1 1\n",
    "2 2 2\n1 0 1 2\n0 1 2 1\n",
    "1000000000 1000000000 1\n500000000 0 500000000 1000000000\n",
    "10 10 3\n2 2 2 5\n5 1 5 9\n1 5 9 5\n",
    "6 6 10\n1 0 1 6\n2 0 2 6\n3 0 3 6\n4 0 4 6\n5 0 5 6\n0 1 6 1\n0 2 6 2\n0 3 6 3\n0 4 6 4\n0 5 6 5\n",
    "1000000000 1000000000 4\n1 0 1 999999999\n999999999 1 999999999 1000000000\n0 500 999999999 500\n1 999999 1000000000 999999\n",
    "5 2 3\n1 0 1 1\n1 2 1 2\n3 0 3 2\n",
]


def _ok(segs, cand):
    vert, coord, lo, hi = cand
    for v, c, l, h in segs:
        if v == vert and c == coord:
            if not (h < lo or hi < l):
                return False
    return True


@st.composite
def _gen(draw):
    big = draw(st.integers(0, 5)) == 0
    if big:
        W = draw(st.integers(2, 10**9))
        H = draw(st.integers(1, 10**9))
    else:
        W = draw(st.integers(2, 20))
        H = draw(st.integers(1, 20))
    k = draw(st.integers(1, 120))
    segs = []
    for _ in range(k):
        vert = draw(st.booleans()) if H >= 2 else True
        if vert:
            coord = draw(st.integers(1, W - 1))
            full = draw(st.integers(0, 4)) == 0
            if full:
                lo, hi = 0, H
            else:
                a = draw(st.integers(0, H))
                b = draw(st.integers(0, H))
                if a == b:
                    continue
                lo, hi = min(a, b), max(a, b)
        else:
            coord = draw(st.integers(1, H - 1))
            full = draw(st.integers(0, 4)) == 0
            if full:
                lo, hi = 0, W
            else:
                a = draw(st.integers(0, W))
                b = draw(st.integers(0, W))
                if a == b:
                    continue
                lo, hi = min(a, b), max(a, b)
        cand = (vert, coord, lo, hi)
        if _ok(segs, cand):
            segs.append(cand)
    if not segs:
        segs.append((True, 1, 0, H))
    lines = ["%d %d %d" % (W, H, len(segs))]
    for vert, c, lo, hi in segs:
        if vert:
            lines.append("%d %d %d %d" % (c, lo, c, hi))
        else:
            lines.append("%d %d %d %d" % (lo, c, hi, c))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
