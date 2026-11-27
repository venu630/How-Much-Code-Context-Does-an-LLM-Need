import hypothesis.strategies as st


def _fmt(V, edges):
    lines = ["%d %d" % (V, len(edges))]
    for u, v, c in edges:
        lines.append("%d %d %d" % (u, v, c))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    # sample
    "4 5\n0 1 2\n0 2 1\n1 2 1\n1 3 1\n2 3 2\n",
    # minimal, zero capacity
    "2 1\n0 1 0\n",
    # minimal, max capacity
    "2 1\n0 1 10000\n",
    # no path from source to sink
    "3 2\n1 2 5\n2 0 7\n",
    # classic zigzag with large capacities
    "4 5\n0 1 10000\n0 2 10000\n1 2 1\n1 3 10000\n2 3 10000\n",
    # parallel edges and an edge into the source
    "3 5\n0 1 3\n0 1 4\n1 2 5\n1 2 1\n2 0 9\n",
    # chain with a bottleneck
    "5 4\n0 1 9\n1 2 3\n2 3 8\n3 4 7\n",
    # residual reverse edge usage
    "6 8\n0 1 5\n0 2 5\n1 3 5\n2 3 5\n1 4 3\n3 5 6\n4 5 4\n2 4 2\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        # small graphs, small capacities
        V = draw(st.integers(2, 8))
        E = draw(st.integers(1, 20))
        cap = st.integers(0, 20)
    elif mode == 1:
        # medium graphs, moderate capacities
        V = draw(st.integers(2, 30))
        E = draw(st.integers(1, 60))
        cap = st.integers(0, 50)
    elif mode == 2:
        # few edges, large capacities
        V = draw(st.integers(2, 6))
        E = draw(st.integers(1, 8))
        cap = st.one_of(st.integers(0, 10000), st.sampled_from([0, 1, 10000]))
    else:
        # up to 100 vertices, edges biased so that source and sink are touched
        V = draw(st.integers(2, 100))
        E = draw(st.integers(1, 80))
        cap = st.integers(0, 30)

    edges = []
    for _ in range(E):
        kind = draw(st.integers(0, 5))
        if kind == 0:
            # edge out of the source
            u = 0
            v = draw(st.integers(1, V - 1))
        elif kind == 1:
            # edge into the sink
            u = draw(st.integers(0, V - 2))
            v = V - 1
        else:
            u = draw(st.integers(0, V - 1))
            v = draw(st.integers(0, V - 1))
            if u == v:
                v = (u + 1) % V
        c = draw(cap)
        edges.append((u, v, c))
    return _fmt(V, edges)


def inputs():
    return _gen()
