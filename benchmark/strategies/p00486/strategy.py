import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "5 4\n3\n1 1\n3 4\n5 3\n",
    "4 6\n8\n1 3\n3 2\n4 4\n2 5\n2 3\n3 3\n3 4\n2 4\n",
    "1 1\n1\n1 1\n",
    "3 3\n4\n1 1\n1 3\n3 1\n3 3\n",
    "1000000000 1000000000\n4\n1 1\n1 1000000000\n1000000000 1\n1000000000 1000000000\n",
    "10 1\n5\n1 1\n3 1\n5 1\n7 1\n9 1\n",
    "3 3\n9\n1 1\n1 2\n1 3\n2 1\n2 2\n2 3\n3 1\n3 2\n3 3\n",
    "1000000000 1000000000\n2\n123456789 987654321\n987654321 123456789\n",
    "2 2\n2\n1 2\n2 1\n",
]


def _fmt(w, h, pts):
    lines = ["%d %d" % (w, h), str(len(pts))]
    lines += ["%d %d" % p for p in pts]
    return "\n".join(lines) + "\n"


@st.composite
def _random_pts(draw):
    big = draw(st.booleans())
    if big:
        w = draw(st.integers(1, 10**9))
        h = draw(st.integers(1, 10**9))
    else:
        w = draw(st.integers(1, 12))
        h = draw(st.integers(1, 12))
    maxn = min(200, w * h)
    pts = draw(st.lists(
        st.tuples(st.integers(1, w), st.integers(1, h)),
        min_size=1, max_size=maxn, unique=True))
    return _fmt(w, h, pts)


@st.composite
def _symmetric_pts(draw):
    big = draw(st.booleans())
    if big:
        w = draw(st.integers(1, 10**9))
        h = draw(st.integers(1, 10**9))
    else:
        w = draw(st.integers(1, 15))
        h = draw(st.integers(1, 15))
    base = draw(st.lists(
        st.tuples(st.integers(1, w), st.integers(1, h)),
        min_size=1, max_size=40))
    kind = draw(st.integers(0, 2))
    s = set()
    for (x, y) in base:
        s.add((x, y))
        if kind in (0, 2):
            s.add((w + 1 - x, y))
        if kind in (1, 2):
            s.add((x, h + 1 - y))
        if kind == 2:
            s.add((w + 1 - x, h + 1 - y))
    pts = sorted(s)
    pts = draw(st.permutations(pts))
    pts = list(pts)[:200]
    return _fmt(w, h, pts)


@st.composite
def _line_pts(draw):
    w = draw(st.sampled_from([1, 2, 5, 50, 10**9]))
    h = draw(st.sampled_from([1, 2, 5, 50, 10**9]))
    if draw(st.booleans()):
        y = draw(st.integers(1, h))
        xs = draw(st.lists(st.integers(1, w), min_size=1,
                           max_size=min(200, w), unique=True))
        pts = [(x, y) for x in xs]
    else:
        x = draw(st.integers(1, w))
        ys = draw(st.lists(st.integers(1, h), min_size=1,
                           max_size=min(200, h), unique=True))
        pts = [(x, y) for y in ys]
    return _fmt(w, h, pts)


def inputs():
    return st.one_of(_random_pts(), _symmetric_pts(), _line_pts())
