import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, edges):
    lines = ["%d %d" % (n, len(edges))]
    for a, b, c in edges:
        lines.append("%d %d %d" % (a, b, c))
    return "\n".join(lines) + "\n"


def _complete(n, wf):
    edges = []
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            edges.append((i, j, wf(i, j)))
    return edges


EXAMPLES = [
    "3 3\n1 2 1\n1 3 1\n2 3 3\n",
    "3 2\n1 2 1\n2 3 1\n",
    "2 1\n1 2 1000\n",
    _fmt(10, _complete(10, lambda i, j: 1)),
    _fmt(12, _complete(12, lambda i, j: (i * 37 + j * 91) % 1000 + 1)),
    _fmt(100, [(i, i + 1, (i * 13) % 1000 + 1) for i in range(1, 100)]),
    _fmt(100, [(1, i, 1000) for i in range(2, 101)]),
    _fmt(20, [(i, i + 1, 1) for i in range(1, 20)] + [(i, i + 2, 2) for i in range(1, 19)] + [(i, i + 3, 1000) for i in range(1, 18)]),
]


@st.composite
def _graph(draw):
    n = draw(st.integers(2, 30))
    maxw = draw(st.sampled_from([1, 2, 3, 5, 10, 1000]))
    perm = draw(st.permutations(list(range(1, n + 1))))
    tree = set()
    for i in range(1, n):
        p = draw(st.integers(0, i - 1))
        a, b = perm[i], perm[p]
        tree.add((min(a, b), max(a, b)))
    others = [(i, j) for i in range(1, n + 1) for j in range(i + 1, n + 1) if (i, j) not in tree]
    extra = []
    if others:
        k = min(len(others), 150)
        idxs = draw(st.lists(st.integers(0, len(others) - 1), max_size=k, unique=True))
        extra = [others[i] for i in idxs]
    pairs = list(tree) + extra
    pairs = draw(st.permutations(pairs))
    edges = []
    for a, b in pairs:
        c = draw(st.integers(1, maxw))
        if draw(st.booleans()):
            a, b = b, a
        edges.append((a, b, c))
    return _fmt(n, edges)


def inputs():
    return _graph()
