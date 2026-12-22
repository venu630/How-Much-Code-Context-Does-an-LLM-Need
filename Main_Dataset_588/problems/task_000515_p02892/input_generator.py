import hypothesis.strategies as st


def _fmt(n, edges):
    m = [["0"] * n for _ in range(n)]
    for a, b in edges:
        if a != b:
            m[a][b] = "1"
            m[b][a] = "1"
    return str(n) + "\n" + "\n".join("".join(r) for r in m) + "\n"


def _path(n):
    return _fmt(n, [(i, i + 1) for i in range(n - 1)])


def _cycle(n):
    return _fmt(n, [(i, (i + 1) % n) for i in range(n)])


def _complete(n):
    return _fmt(n, [(i, j) for i in range(n) for j in range(i + 1, n)])


def _star(n):
    return _fmt(n, [(0, i) for i in range(1, n)])


EXAMPLES = [
    "2\n01\n10\n",
    "3\n011\n101\n110\n",
    "6\n010110\n101001\n010100\n101000\n100000\n010000\n",
    _path(140),
    _complete(6),
    _star(30),
    _cycle(6),
    _cycle(5),
    _fmt(8, [(i, j) for i in range(4) for j in range(4, 8)]),
    _fmt(3, [(0, 1), (1, 2)]),
]


@st.composite
def _graph(draw):
    size_mode = draw(st.integers(0, 3))
    if size_mode == 0:
        n = draw(st.integers(2, 6))
    elif size_mode == 1:
        n = draw(st.integers(2, 20))
    elif size_mode == 2:
        n = draw(st.integers(2, 60))
    else:
        n = draw(st.integers(60, 140))

    # random spanning tree
    edges = set()
    depth = [0] * n
    tree_mode = draw(st.integers(0, 2))
    for i in range(1, n):
        if tree_mode == 0:
            p = i - 1  # path-like
        elif tree_mode == 1:
            p = draw(st.integers(max(0, i - 3), i - 1))
        else:
            p = draw(st.integers(0, i - 1))
        edges.add((p, i))
        depth[i] = depth[p] + 1

    extra_mode = draw(st.integers(0, 2))
    max_extra = min(200, n * (n - 1) // 2)
    if extra_mode != 2 and n >= 3:
        k = draw(st.integers(0, max_extra))
        for _ in range(k):
            a = draw(st.integers(0, n - 1))
            b = draw(st.integers(0, n - 1))
            if a == b:
                continue
            if extra_mode == 1 and (depth[a] - depth[b]) % 2 == 0:
                continue
            edges.add((min(a, b), max(a, b)))

    # optionally relabel vertices so vertex 1 isn't always the root
    if draw(st.booleans()):
        perm = draw(st.permutations(list(range(n))))
        edges = {(perm[a], perm[b]) for a, b in edges}

    return _fmt(n, list(edges))


def inputs():
    return _graph()
