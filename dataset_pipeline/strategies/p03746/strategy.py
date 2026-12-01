# MASK_UNREACHABLE
import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, edges):
    lines = ["%d %d" % (n, len(edges))]
    for a, b in edges:
        if a > b:
            a, b = b, a
        lines.append("%d %d" % (a, b))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "2 1\n1 2\n",
    "5 6\n1 3\n1 4\n2 3\n1 5\n3 5\n2 4\n",
    "7 8\n1 2\n2 3\n3 4\n4 5\n5 6\n6 7\n3 5\n2 6\n",
    "3 3\n1 2\n2 3\n1 3\n",
    _fmt(6, [(1, i) for i in range(2, 7)]),
    _fmt(10, [(i, i + 1) for i in range(1, 10)]),
    _fmt(7, [(a, b) for a in range(1, 8) for b in range(a + 1, 8)]),
    _fmt(150, [(i, i + 1) for i in range(1, 150)]),
]


@st.composite
def _graph(draw):
    n = draw(st.integers(2, 80))
    perm = draw(st.permutations(list(range(1, n + 1))))
    edges = set()
    for i in range(2, n + 1):
        mode = draw(st.integers(0, 2))
        if mode == 0:
            p = i - 1
        elif mode == 1:
            p = 1
        else:
            p = draw(st.integers(1, i - 1))
        a, b = perm[i - 1], perm[p - 1]
        edges.add((min(a, b), max(a, b)))
    max_extra = n * (n - 1) // 2 - len(edges)
    k = draw(st.integers(0, min(max_extra, 150)))
    if k > 0:
        pairs = draw(st.lists(
            st.tuples(st.integers(1, n), st.integers(1, n)),
            min_size=0, max_size=k))
        for a, b in pairs:
            if a != b:
                edges.add((min(a, b), max(a, b)))
    edges = list(edges)
    edges = draw(st.permutations(edges))
    return _fmt(n, edges)


def inputs():
    return _graph()
