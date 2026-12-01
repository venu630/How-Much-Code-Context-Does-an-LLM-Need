import hypothesis.strategies as st


def _fmt(n, u, v, edges):
    lines = ["%d %d %d" % (n, u, v)]
    for a, b in edges:
        lines.append("%d %d" % (a, b))
    return "\n".join(lines) + "\n"


def _path(n, u, v):
    return _fmt(n, u, v, [(i, i + 1) for i in range(1, n)])


def _star(n, u, v):
    return _fmt(n, u, v, [(1, i) for i in range(2, n + 1)])


EXAMPLES = [
    "5 4 1\n1 2\n2 3\n3 4\n3 5\n",
    "5 4 5\n1 2\n1 3\n1 4\n1 5\n",
    "2 1 2\n1 2\n",
    "9 6 1\n1 2\n2 3\n3 4\n4 5\n5 6\n4 7\n7 8\n8 9\n",
    "2 2 1\n2 1\n",
    _path(200, 1, 200),
    _path(200, 200, 1),
    _path(200, 100, 101),
    _star(200, 2, 1),
    _star(200, 1, 3),
]


@st.composite
def _tree(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    shape = draw(st.sampled_from(["random", "path", "star", "caterpillar", "deep"]))

    parents = []
    for i in range(1, n):
        if shape == "random":
            p = draw(st.integers(min_value=0, max_value=i - 1))
        elif shape == "path":
            p = i - 1
        elif shape == "star":
            p = 0
        elif shape == "caterpillar":
            spine = max(1, n // 2)
            if i < spine:
                p = i - 1
            else:
                p = draw(st.integers(min_value=0, max_value=spine - 1))
        else:
            lo = max(0, i - 3)
            p = draw(st.integers(min_value=lo, max_value=i - 1))
        parents.append((p, i))

    relabel = draw(st.booleans())
    if relabel:
        perm = draw(st.permutations(list(range(1, n + 1))))
    else:
        perm = list(range(1, n + 1))

    edges = []
    for p, c in parents:
        a, b = perm[p], perm[c]
        if draw(st.booleans()):
            a, b = b, a
        edges.append((a, b))

    shuffle_edges = draw(st.booleans())
    if shuffle_edges:
        edges = draw(st.permutations(edges))

    u = draw(st.integers(min_value=1, max_value=n))
    v = draw(st.integers(min_value=1, max_value=n).filter(lambda x: x != u))
    return _fmt(n, u, v, edges)


def inputs():
    return _tree()
