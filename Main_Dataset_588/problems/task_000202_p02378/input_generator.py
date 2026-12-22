import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(x, y, edges):
    lines = ["%d %d %d" % (x, y, len(edges))]
    for a, b in edges:
        lines.append("%d %d" % (a, b))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3 4 6\n0 0\n0 2\n0 3\n1 1\n2 1\n2 3\n",
    "1 1 0\n",
    "1 1 1\n0 0\n",
    "100 100 0\n",
    _fmt(100, 100, [(i, i) for i in range(100)]),
    _fmt(100, 1, [(i, 0) for i in range(100)]),
    _fmt(1, 100, [(0, j) for j in range(100)]),
    _fmt(15, 15, [(i, j) for i in range(15) for j in range(15)]),
    _fmt(50, 50, [(i, i) for i in range(50)] + [(i, i + 1) for i in range(49)]),
    _fmt(5, 7, [(0, 6), (4, 0), (2, 3)]),
]


@st.composite
def _gen(draw):
    x = draw(st.one_of(st.integers(1, 8), st.integers(1, 100)))
    y = draw(st.one_of(st.integers(1, 8), st.integers(1, 100)))
    total = x * y
    mode = draw(st.integers(0, 3))
    edges = []
    if mode == 0:
        # random unique edges
        k = draw(st.integers(0, min(total, 300)))
        idxs = draw(st.lists(st.integers(0, total - 1), min_size=k, max_size=k, unique=True))
        edges = [(i // y, i % y) for i in idxs]
    elif mode == 1:
        # path-like structure (long BFS/DFS chains)
        m = min(x, y)
        for i in range(m):
            edges.append((i, i))
            if i + 1 < y:
                edges.append((i, i + 1))
        perm = draw(st.permutations(edges)) if len(edges) <= 200 else edges
        edges = list(perm)[:400]
    elif mode == 2:
        # dense small block
        bx = min(x, draw(st.integers(1, 15)))
        by = min(y, draw(st.integers(1, 15)))
        edges = [(i, j) for i in range(bx) for j in range(by)]
        keep = draw(st.lists(st.booleans(), min_size=len(edges), max_size=len(edges)))
        edges = [e for e, k in zip(edges, keep) if k]
    else:
        # few edges, many isolated vertices / stars
        k = draw(st.integers(0, min(total, 20)))
        restrict = draw(st.integers(1, y))
        cand = x * restrict
        k = min(k, cand)
        idxs = draw(st.lists(st.integers(0, cand - 1), min_size=k, max_size=k, unique=True))
        edges = [(i // restrict, i % restrict) for i in idxs]
    return _fmt(x, y, edges)


def inputs():
    return _gen()
