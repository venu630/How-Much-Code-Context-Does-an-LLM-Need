import hypothesis.strategies as st

SAMPLE = """6 7
1 2
1 4
2 3
2 5
3 4
4 5
4 6
2 1
1 2
3 3
1 2
1 3
2 3
4 3
1 2
2 3
3 4
5 4
1 2
2 3
3 4
4 5
0 0
"""


def _fmt(n, edges):
    lines = ["%d %d" % (n, len(edges))]
    for u, v in edges:
        lines.append("%d %d" % (u, v))
    return "\n".join(lines)


def _path(n):
    return _fmt(n, [(i, i + 1) for i in range(1, n)])


def _star(n):
    return _fmt(n, [(1, i) for i in range(2, n + 1)])


def _kbip(a, b):
    edges = []
    for i in range(1, a + 1):
        for j in range(a + 1, a + b + 1):
            edges.append((i, j))
    return _fmt(a + b, edges)


def _cycle(n):
    edges = [(i, i + 1) for i in range(1, n)] + [(1, n)]
    return _fmt(n, edges)


EXAMPLES = [
    SAMPLE,
    "2 1\n1 2\n0 0\n",
    "3 3\n1 2\n1 3\n2 3\n0 0\n",
    _path(200) + "\n" + _path(199) + "\n0 0\n",
    _star(50) + "\n" + _star(51) + "\n" + _cycle(7) + "\n" + _cycle(8) + "\n0 0\n",
    _kbip(10, 12) + "\n" + _kbip(9, 9) + "\n0 0\n",
    _cycle(199) + "\n" + _cycle(3) + "\n" + _cycle(4) + "\n0 0\n",
    "4 5\n1 2\n2 3\n3 4\n1 4\n2 4\n5 4\n1 2\n1 3\n1 4\n1 5\n0 0\n",
]


@st.composite
def _dataset(draw):
    size_kind = draw(st.integers(0, 3))
    if size_kind == 0:
        n = draw(st.integers(2, 6))
    elif size_kind == 3:
        n = draw(st.integers(2, 200))
    else:
        n = draw(st.integers(2, 40))
    perm = draw(st.permutations(list(range(1, n + 1))))
    parent = [None] * n
    depth = [0] * n
    edges = set()
    for i in range(1, n):
        p = draw(st.integers(0, i - 1))
        parent[i] = p
        depth[i] = depth[p] + 1
        a, b = perm[i], perm[p]
        edges.add((min(a, b), max(a, b)))
    bipartite = draw(st.booleans())
    k = draw(st.integers(0, min(60, 1000 - len(edges))))
    pairs = draw(st.lists(st.tuples(st.integers(0, n - 1), st.integers(0, n - 1)),
                          min_size=k, max_size=k))
    for x, y in pairs:
        if x == y:
            continue
        if bipartite and depth[x] % 2 == depth[y] % 2:
            continue
        a, b = perm[x], perm[y]
        e = (min(a, b), max(a, b))
        if len(edges) >= 1000:
            break
        edges.add(e)
    el = sorted(edges)
    if draw(st.booleans()):
        el = draw(st.permutations(el))
    return _fmt(n, el)


@st.composite
def _inputs(draw):
    t = draw(st.integers(1, 4))
    ds = [draw(_dataset()) for _ in range(t)]
    return "\n".join(ds) + "\n0 0\n"


def inputs():
    return _inputs()
