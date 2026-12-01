import hypothesis.strategies as st


def _fmt(n, edges):
    lines = [str(n)] + [f"{a} {b}" for a, b in edges]
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3\n1 2\n2 3\n",
    "4\n1 2\n2 3\n2 4\n",
    "6\n1 2\n2 3\n3 4\n2 5\n5 6\n",
    "2\n1 2\n",
    "4\n1 2\n2 3\n3 4\n",
    _fmt(200, [(i, i + 1) for i in range(1, 200)]),
    _fmt(199, [(i, i + 1) for i in range(1, 199)]),
    _fmt(200, [(i, i + 1) for i in range(1, 100)] + [(i, i + 100) for i in range(1, 101)]),
    "5\n1 2\n1 3\n1 4\n1 5\n",
    "7\n1 2\n2 3\n3 4\n4 5\n2 6\n6 7\n",
]


@st.composite
def _random_parents(draw, k, path_bias):
    parents = []
    for i in range(1, k):
        if path_bias and draw(st.booleans()):
            parents.append(i - 1)
        else:
            parents.append(draw(st.integers(0, i - 1)))
    return parents


@st.composite
def _tree(draw):
    mode = draw(st.sampled_from(["core", "core", "core", "random", "small"]))
    path_bias = draw(st.booleans())
    edges = []
    if mode == "core":
        k = draw(st.integers(2, 100))
        parents = draw(_random_parents(k, path_bias))
        deg = [0] * k
        for i, p in enumerate(parents, start=1):
            edges.append((p, i))
            deg[p] += 1
            deg[i] += 1
        n = k
        for v in range(k):
            if deg[v] <= 1 or draw(st.booleans()):
                edges.append((v, n))
                n += 1
    else:
        if mode == "small":
            n = draw(st.integers(2, 10))
        else:
            n = draw(st.integers(2, 200))
        parents = draw(_random_parents(n, path_bias))
        for i, p in enumerate(parents, start=1):
            edges.append((p, i))
    perm = draw(st.permutations(list(range(1, n + 1))))
    edges = draw(st.permutations(edges))
    out = []
    for a, b in edges:
        a, b = perm[a], perm[b]
        if draw(st.booleans()):
            a, b = b, a
        out.append((a, b))
    return _fmt(n, out)


def inputs():
    return _tree()
