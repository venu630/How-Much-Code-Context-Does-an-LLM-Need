import math
import string
import itertools
from hypothesis import strategies as st

MAXV = 10**9


def _fmt(pts):
    return str(len(pts)) + "\n" + "".join("%d %d\n" % p for p in pts)


_par = [(i, i * i + 1) for i in range(1, 41)]
_par2 = [(i * i * 100000 + 1, i * 20000000) for i in range(1, 31)]

EXAMPLES = [
    "3\n1 1\n2 4\n3 2\n",
    "2\n1 1\n1 1\n",
    "2\n1 1\n1000000000 1000000000\n",
    "3\n1 1\n1000000000 2\n2 1000000000\n",
    _fmt([(1, 1), (1, MAXV), (MAXV, 1), (MAXV, MAXV), (2, 3)]),
    _fmt(_par),
    _fmt(_par2),
    "4\n5 1\n1 5\n9 5\n5 9\n",
]


def _collinear(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) == 0


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=60))
    if n == 2:
        mode = draw(st.sampled_from(["small", "large", "dup", "ext"]))
        if mode == "dup":
            x = draw(st.integers(1, MAXV))
            y = draw(st.integers(1, MAXV))
            return _fmt([(x, y), (x, y)])
        if mode == "ext":
            return _fmt([(draw(st.sampled_from([1, MAXV])), draw(st.sampled_from([1, MAXV]))) for _ in range(2)])
        hi = 30 if mode == "small" else MAXV
        return _fmt([(draw(st.integers(1, hi)), draw(st.integers(1, hi))) for _ in range(2)])
    mode = draw(st.sampled_from(["small", "medium", "large", "edge"]))
    if mode == "small":
        lo, hi = 1, 25
    elif mode == "medium":
        lo, hi = 1, 1000
    elif mode == "large":
        lo, hi = 1, MAXV
    else:
        lo, hi = 1, MAXV
    pts = []
    attempts = 0
    while len(pts) < n and attempts < n * 6:
        attempts += 1
        if mode == "edge":
            x = draw(st.one_of(st.integers(1, 50), st.integers(MAXV - 50, MAXV), st.integers(1, MAXV)))
            y = draw(st.one_of(st.integers(1, 50), st.integers(MAXV - 50, MAXV), st.integers(1, MAXV)))
        else:
            x = draw(st.integers(lo, hi))
            y = draw(st.integers(lo, hi))
        p = (x, y)
        if p in pts:
            continue
        ok = True
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                if _collinear(pts[i], pts[j], p):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            pts.append(p)
    if len(pts) < 3:
        pts = [(1, 1), (2, 4), (3, 2)]
    return _fmt(pts)


def inputs():
    return _gen()
