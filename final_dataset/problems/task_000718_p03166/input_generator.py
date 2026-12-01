import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, edges):
    lines = ["%d %d" % (n, len(edges))]
    for x, y in edges:
        lines.append("%d %d" % (x, y))
    return "\n".join(lines) + "\n"


def _chain(n):
    return _fmt(n, [(i, i + 1) for i in range(1, n)])


def _complete(n):
    return _fmt(n, [(i, j) for i in range(1, n + 1) for j in range(i + 1, n + 1)])


def _rev_chain(n):
    return _fmt(n, [(i + 1, i) for i in range(1, n)])


EXAMPLES = [
    "4 5\n1 2\n1 3\n3 2\n2 4\n3 4\n",
    "6 3\n2 3\n4 5\n5 6\n",
    "5 8\n5 3\n2 3\n2 4\n5 2\n5 1\n1 4\n4 3\n1 3\n",
    "2 1\n1 2\n",
    "2 1\n2 1\n",
    _chain(200),
    _rev_chain(150),
    _complete(20),
    _fmt(200, [(1, i) for i in range(2, 201)]),
    _fmt(200, [(i, 200) for i in range(1, 200)]),
]


@st.composite
def _dag(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        n = draw(st.integers(2, 8))
    elif mode == 1:
        n = draw(st.integers(2, 40))
    else:
        n = draw(st.integers(2, 200))
    order = draw(st.permutations(list(range(1, n + 1))))
    maxe = min(200, n * (n - 1) // 2)

    if mode == 3:
        # long path-ish structure: a chain through order plus some extra forward edges
        L = draw(st.integers(1, min(n - 1, maxe)))
        start = draw(st.integers(0, n - 1 - L))
        pairs = set((start + k, start + k + 1) for k in range(L))
        extra_cap = maxe - len(pairs)
        if extra_cap > 0:
            extras = draw(st.lists(
                st.tuples(st.integers(0, n - 1), st.integers(0, n - 1))
                .filter(lambda t: t[0] != t[1])
                .map(lambda t: (min(t), max(t))),
                max_size=min(extra_cap, 50)))
            for e in extras:
                if len(pairs) >= maxe:
                    break
                pairs.add(e)
        pairs = list(pairs)
        pairs = draw(st.permutations(pairs))
    else:
        pairs = draw(st.lists(
            st.tuples(st.integers(0, n - 1), st.integers(0, n - 1))
            .filter(lambda t: t[0] != t[1])
            .map(lambda t: (min(t), max(t))),
            min_size=1, max_size=maxe, unique=True))
    edges = [(order[i], order[j]) for i, j in pairs]
    return _fmt(n, edges)


def inputs():
    return _dag()
