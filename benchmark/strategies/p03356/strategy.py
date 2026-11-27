import itertools
from hypothesis import strategies as st


def _fmt(n, p, edges):
    lines = [f"{n} {len(edges)}", " ".join(map(str, p))]
    for x, y in edges:
        lines.append(f"{x} {y}")
    return "\n".join(lines) + "\n"


def _chain_example():
    n = 200
    p = list(range(n, 0, -1))
    edges = [(i, i + 1) for i in range(1, n)]
    return _fmt(n, p, edges)


def _star_example():
    n = 150
    p = [((i * 7) % n) + 1 for i in range(n)]
    edges = [(1, i) for i in range(2, n + 1)]
    return _fmt(n, p, edges)


def _blocks_example():
    n = 64
    p = [((i + 3) % n) + 1 for i in range(n)]
    edges = []
    # binary merge tree for rank-equal merges, then mixed ranks
    step = 1
    while step < 32:
        for s in range(1, 33, 2 * step):
            edges.append((s, s + step))
        step *= 2
    for i in range(33, 64):
        edges.append((i + 1, 1))
    return _fmt(n, p, edges)


EXAMPLES = [
    "5 2\n5 3 1 4 2\n1 3\n5 4\n",
    "3 2\n3 2 1\n1 2\n2 3\n",
    "10 8\n5 3 6 8 7 10 9 1 2 4\n3 1\n4 1\n5 9\n2 5\n6 5\n3 5\n8 9\n7 9\n",
    "5 1\n1 2 3 4 5\n1 5\n",
    "2 1\n2 1\n2 1\n",
    "4 6\n4 3 2 1\n1 2\n1 3\n1 4\n2 3\n2 4\n3 4\n",
    _chain_example(),
    _star_example(),
    _blocks_example(),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(2, 200))
    p = draw(st.permutations(list(range(1, n + 1))))
    maxm = min(200, n * (n - 1) // 2)
    mode = draw(st.sampled_from(["random", "random", "chain", "star", "tree"]))
    if mode == "random":
        pair = st.tuples(st.integers(1, n), st.integers(1, n)).filter(lambda t: t[0] != t[1])
        edges = draw(st.lists(pair, min_size=1, max_size=maxm,
                              unique_by=lambda t: frozenset(t)))
    elif mode == "chain":
        order = draw(st.permutations(list(range(1, n + 1))))
        k = draw(st.integers(1, min(n - 1, maxm)))
        edges = []
        for i in range(k):
            a, b = order[i], order[i + 1]
            if draw(st.booleans()):
                a, b = b, a
            edges.append((a, b))
    elif mode == "star":
        c = draw(st.integers(1, n))
        others = [v for v in range(1, n + 1) if v != c]
        k = draw(st.integers(1, min(len(others), maxm)))
        sel = draw(st.permutations(others))[:k]
        edges = []
        for v in sel:
            edges.append((c, v) if draw(st.booleans()) else (v, c))
    else:
        order = draw(st.permutations(list(range(1, n + 1))))
        k = draw(st.integers(1, min(n - 1, maxm)))
        edges = []
        for i in range(1, k + 1):
            par = order[draw(st.integers(0, i - 1))]
            v = order[i]
            edges.append((par, v) if draw(st.booleans()) else (v, par))
        edges = draw(st.permutations(edges))
    return _fmt(n, p, list(edges))


def inputs():
    return _gen()
