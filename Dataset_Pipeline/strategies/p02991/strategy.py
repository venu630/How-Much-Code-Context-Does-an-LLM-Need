import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(N, edges, S, T):
    lines = [f"{N} {len(edges)}"]
    for u, v in edges:
        lines.append(f"{u} {v}")
    lines.append(f"{S} {T}")
    return "\n".join(lines) + "\n"


@st.composite
def _random_graph(draw):
    N = draw(st.integers(2, 40))
    maxm = min(200, N * (N - 1))
    pairs = st.tuples(st.integers(1, N), st.integers(1, N)).filter(lambda p: p[0] != p[1])
    edges = draw(st.lists(pairs, min_size=0, max_size=maxm, unique=True))
    S = draw(st.integers(1, N))
    T = draw(st.integers(1, N).filter(lambda x: x != S))
    return _fmt(N, edges, S, T)


@st.composite
def _cycle_graph(draw):
    N = draw(st.integers(2, 40))
    perm = draw(st.permutations(list(range(1, N + 1))))
    k = draw(st.integers(2, N))
    cyc = list(perm[:k])
    edges = set()
    for i in range(k):
        edges.add((cyc[i], cyc[(i + 1) % k]))
    # extra chords
    extra = draw(st.integers(0, min(60, N * (N - 1) - len(edges))))
    pairs = st.tuples(st.integers(1, N), st.integers(1, N)).filter(lambda p: p[0] != p[1])
    more = draw(st.lists(pairs, min_size=0, max_size=extra))
    for p in more:
        if len(edges) >= 200:
            break
        edges.add(p)
    edges = list(edges)
    edges = draw(st.permutations(edges))
    S = draw(st.integers(1, N))
    T = draw(st.integers(1, N).filter(lambda x: x != S))
    return _fmt(N, list(edges), S, T)


@st.composite
def _dense_graph(draw):
    N = draw(st.integers(2, 14))
    allp = [(u, v) for u in range(1, N + 1) for v in range(1, N + 1) if u != v]
    keep = draw(st.lists(st.booleans(), min_size=len(allp), max_size=len(allp)))
    full = draw(st.booleans())
    edges = [p for p, b in zip(allp, keep) if b or full]
    S = draw(st.integers(1, N))
    T = draw(st.integers(1, N).filter(lambda x: x != S))
    return _fmt(N, edges, S, T)


@st.composite
def _path_graph(draw):
    L = draw(st.integers(1, 20))
    N = 3 * L + 1 + draw(st.integers(0, 5))
    edges = [(i, i + 1) for i in range(1, 3 * L + 1)]
    S = 1
    T = draw(st.sampled_from([3 * L + 1, draw(st.integers(2, N))]))
    if T == S:
        T = 2
    return _fmt(N, edges, S, T)


def inputs():
    return st.one_of(_random_graph(), _cycle_graph(), _cycle_graph(), _dense_graph(), _path_graph())


def _complete(n, S, T):
    edges = [(u, v) for u in range(1, n + 1) for v in range(1, n + 1) if u != v]
    return _fmt(n, edges, S, T)


def _layered():
    # layers of 3 nodes, edges between consecutive layers fully
    layers = 12
    w = 3
    N = layers * w
    edges = []
    for l in range(layers - 1):
        for a in range(w):
            for b in range(w):
                edges.append((l * w + a + 1, (l + 1) * w + b + 1))
    return _fmt(N, edges, 1, (layers - 1) * w + 1)


EXAMPLES = [
    "4 4\n1 2\n2 3\n3 4\n4 1\n1 3\n",
    "3 3\n1 2\n2 3\n3 1\n1 2\n",
    "2 0\n1 2\n",
    "6 8\n1 2\n2 3\n3 4\n4 5\n5 1\n1 4\n1 5\n4 6\n1 6\n",
    "2 2\n1 2\n2 1\n2 1\n",
    _fmt(40, [(i, i % 40 + 1) for i in range(1, 41)], 1, 40),
    _complete(15, 1, 2),
    _layered(),
    _fmt(10, [(i, i + 1) for i in range(1, 10)], 1, 10),
]
