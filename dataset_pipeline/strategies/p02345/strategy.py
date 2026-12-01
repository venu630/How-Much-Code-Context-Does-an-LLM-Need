import hypothesis.strategies as st

INF = 2**31 - 1


def _fmt(n, queries):
    lines = ["%d %d" % (n, len(queries))]
    for c, x, y in queries:
        lines.append("%d %d %d" % (c, x, y))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3 5\n0 0 1\n0 1 2\n0 2 3\n1 0 2\n1 1 2\n",
    "1 3\n1 0 0\n0 0 5\n1 0 0\n",
    "1 1\n1 0 0\n",
    "1 1\n0 0 0\n",
    "2 4\n0 1 2147483646\n1 0 1\n1 1 1\n1 0 0\n",
    _fmt(8, [(0, i, 100 - i) for i in range(8)]
         + [(1, a, b) for a in range(8) for b in range(a, 8)]),
    _fmt(200, [(0, i, (i * 7919) % 1000) for i in range(0, 200, 3)]
         + [(1, 0, 199), (1, 1, 198), (1, 63, 64), (1, 127, 128), (1, 199, 199), (1, 0, 0)]),
    _fmt(5, [(0, 2, 0), (0, 2, 0), (1, 0, 4), (0, 2, 10), (1, 1, 3), (1, 3, 4)]),
    _fmt(100, [(1, i, 99 - i) for i in range(50)]),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 200)))
    q = draw(st.integers(1, 200))
    find_bias = draw(st.sampled_from([0.3, 0.5, 0.7, 0.9]))
    val_strat = st.one_of(
        st.integers(0, 10),
        st.integers(0, INF - 1),
        st.sampled_from([0, INF - 1, INF - 2]),
    )
    queries = []
    for _ in range(q):
        r = draw(st.integers(0, 99))
        if r < int(find_bias * 100):
            x = draw(st.integers(0, n - 1))
            y = draw(st.integers(x, n - 1))
            queries.append((1, x, y))
        else:
            x = draw(st.integers(0, n - 1))
            y = draw(val_strat)
            queries.append((0, x, y))
    if not any(c == 1 for c, _, _ in queries):
        x = draw(st.integers(0, n - 1))
        y = draw(st.integers(x, n - 1))
        queries[-1] = (1, x, y)
    return _fmt(n, queries)


def inputs():
    return _gen()
