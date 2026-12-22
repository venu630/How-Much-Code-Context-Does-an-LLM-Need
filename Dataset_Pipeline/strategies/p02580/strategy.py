import math
import string
import itertools
from hypothesis import strategies as st


EXAMPLES = [
    "2 3 3\n2 2\n1 1\n1 3\n",
    "3 3 4\n3 3\n3 1\n1 1\n1 2\n",
    "5 5 10\n2 5\n4 3\n2 3\n5 5\n2 2\n5 4\n5 3\n5 1\n3 5\n1 4\n",
    "1 1 1\n1 1\n",
    "2 2 4\n1 1\n1 2\n2 1\n2 2\n",
    "300000 1 3\n1 1\n150000 1\n300000 1\n",
    "1 300000 3\n1 1\n2 1\n1 1\n".replace("2 1\n1 1\n", "1 2\n1 300000\n"),
    "4 4 6\n1 1\n2 2\n3 3\n4 4\n1 4\n4 1\n",
    "3 5 1\n2 4\n",
]


def _fmt(H, W, cells):
    lines = ["%d %d %d" % (H, W, len(cells))]
    for (a, b) in cells:
        lines.append("%d %d" % (a, b))
    return "\n".join(lines) + "\n"


@st.composite
def _random_grid(draw):
    H = draw(st.integers(1, 30))
    W = draw(st.integers(1, 30))
    total = H * W
    maxm = min(total, 200)
    idx = draw(st.lists(st.integers(0, total - 1), min_size=1, max_size=maxm, unique=True))
    cells = [(i // W + 1, i % W + 1) for i in idx]
    return _fmt(H, W, cells)


@st.composite
def _dense_grid(draw):
    H = draw(st.integers(1, 12))
    W = draw(st.integers(1, 12))
    total = H * W
    all_idx = list(range(total))
    drop = draw(st.lists(st.integers(0, total - 1), max_size=max(0, total // 4), unique=True))
    ds = set(drop)
    idx = [i for i in all_idx if i not in ds]
    if not idx:
        idx = [0]
    idx = draw(st.permutations(idx))
    cells = [(i // W + 1, i % W + 1) for i in idx]
    return _fmt(H, W, cells)


@st.composite
def _cross_grid(draw):
    H = draw(st.integers(1, 40))
    W = draw(st.integers(1, 40))
    rows = draw(st.lists(st.integers(1, H), min_size=1, max_size=3, unique=True))
    cols = draw(st.lists(st.integers(1, W), min_size=1, max_size=3, unique=True))
    s = set()
    for r in rows:
        for c in range(1, W + 1):
            if draw(st.booleans()):
                s.add((r, c))
    for c in cols:
        for r in range(1, H + 1):
            if draw(st.booleans()):
                s.add((r, c))
    # optionally fill or clear intersections
    for r in rows:
        for c in cols:
            if draw(st.booleans()):
                s.add((r, c))
            else:
                s.discard((r, c))
    if not s:
        s.add((rows[0], cols[0]))
    cells = sorted(s)
    if len(cells) > 200:
        cells = cells[:200]
    cells = draw(st.permutations(cells))
    return _fmt(H, W, cells)


@st.composite
def _line_grid(draw):
    n = draw(st.integers(1, 200))
    vertical = draw(st.booleans())
    k = draw(st.integers(1, min(n, 50)))
    idx = draw(st.lists(st.integers(1, n), min_size=k, max_size=k, unique=True))
    if vertical:
        return _fmt(n, 1, [(i, 1) for i in idx])
    return _fmt(1, n, [(1, i) for i in idx])


def inputs():
    return st.one_of(_random_grid(), _dense_grid(), _cross_grid(), _line_grid())
