import hypothesis.strategies as st


def _fmt(n, edges):
    return str(n) + "\n" + "".join("%d %d\n" % (a, b) for a, b in edges) if edges else str(n) + "\n"


def _star(n, c=1):
    return _fmt(n, [(c, v) for v in range(1, n + 1) if v != c])


def _path(n):
    return _fmt(n, [(i, i + 1) for i in range(1, n)])


def _caterpillar_region(n):
    # root 1 with odd children 2..m, plus a few even vertices hanging off odd ones
    edges = []
    m = max(2, (2 * n) // 3)
    for v in range(2, m + 1):
        edges.append((1, v))
    for v in range(m + 1, n + 1):
        edges.append((2, v))
    return _fmt(n, edges)


EXAMPLES = [
    "5\n1 2\n1 3\n3 4\n3 5\n",
    "2\n1 2\n",
    "3\n1 2\n1 3\n",
    "3\n1 2\n2 3\n",
    _star(10),
    _star(200),
    _caterpillar_region(30),
    _caterpillar_region(200),
    _path(200),
    _star(50, 25),
]


@st.composite
def _tree(draw):
    n = draw(st.integers(2, 200))
    mode = draw(st.sampled_from(["biased", "biased", "biased", "random"]))
    edges = []
    if mode == "biased" and n >= 3:
        k = draw(st.integers(1, n // 3))
        rest = [0] * (k - 1) + [1] * (n - k - 1)
        rest = draw(st.permutations(rest))
        types = [0, 1] + list(rest)
        placed = {0: [0], 1: []}
        par = [None] * n
        for pos in range(1, n):
            t = types[pos]
            opp = placed[1 - t]
            idx = draw(st.integers(0, len(opp) - 1))
            par[pos] = opp[idx]
            placed[t].append(pos)
        others = draw(st.permutations(list(range(2, n + 1))))
        labels = [1] + list(others)
        for pos in range(1, n):
            edges.append((labels[pos], labels[par[pos]]))
    else:
        par = [None] * n
        for i in range(1, n):
            par[i] = draw(st.integers(0, i - 1))
        labels = draw(st.permutations(list(range(1, n + 1))))
        for i in range(1, n):
            edges.append((labels[i], labels[par[i]]))
    edges = list(draw(st.permutations(edges)))
    flips = draw(st.lists(st.booleans(), min_size=len(edges), max_size=len(edges)))
    edges = [(b, a) if f else (a, b) for (a, b), f in zip(edges, flips)]
    return _fmt(n, edges)


def inputs():
    return _tree()
