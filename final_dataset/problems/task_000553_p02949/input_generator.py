import hypothesis.strategies as st


def _fmt(n, p, edges):
    lines = ["%d %d %d" % (n, len(edges), p)]
    for a, b, c in edges:
        lines.append("%d %d %d" % (a, b, c))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3 3 10\n1 2 20\n2 3 30\n1 3 45\n",
    "2 2 10\n1 2 100\n2 2 100\n",
    "4 5 10\n1 2 1\n1 4 1\n3 4 1\n2 2 100\n3 3 100\n",
    "2 1 0\n1 2 1\n",
    "2 1 100000\n1 2 100000\n",
    _fmt(200, 5, [(i, i + 1, 10) for i in range(1, 200)]),
    "4 5 10\n1 2 5\n2 3 20\n3 2 20\n3 4 1\n4 4 1\n",
    "5 7 50\n1 2 60\n2 3 40\n3 1 70\n2 5 10\n3 4 100\n4 5 100\n5 5 49\n",
    "3 4 100000\n1 2 1\n2 1 1\n2 3 1\n3 3 100000\n",
]


@st.composite
def _small_graph(draw):
    n = draw(st.integers(2, 9))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        p = draw(st.integers(0, 20))
        cmax = 30
    elif mode == 1:
        p = draw(st.integers(0, 100))
        cmax = 100
    else:
        p = draw(st.integers(0, 100000))
        cmax = 100000
    # backbone path from 1 to n
    mids = draw(st.permutations(list(range(2, n))))
    k = draw(st.integers(0, len(mids)))
    path = [1] + list(mids[:k]) + [n]
    edges = []
    for i in range(len(path) - 1):
        edges.append((path[i], path[i + 1], draw(st.integers(1, cmax))))
    extra = draw(st.integers(0, 14))
    for _ in range(extra):
        a = draw(st.integers(1, n))
        if draw(st.integers(0, 4)) == 0:
            b = a  # self-loop to encourage cycles
        else:
            b = draw(st.integers(1, n))
        edges.append((a, b, draw(st.integers(1, cmax))))
    order = draw(st.permutations(list(range(len(edges)))))
    edges = [edges[i] for i in order]
    return _fmt(n, p, edges)


@st.composite
def _path_graph(draw):
    n = draw(st.integers(2, 150))
    p = draw(st.integers(0, 100))
    edges = [(i, i + 1, draw(st.integers(1, 200))) for i in range(1, n)]
    extra = draw(st.integers(0, 5))
    for _ in range(extra):
        a = draw(st.integers(1, n))
        edges.append((a, a, draw(st.integers(1, 200))))
    return _fmt(n, p, edges)


def inputs():
    return st.one_of(_small_graph(), _small_graph(), _small_graph(), _path_graph())
