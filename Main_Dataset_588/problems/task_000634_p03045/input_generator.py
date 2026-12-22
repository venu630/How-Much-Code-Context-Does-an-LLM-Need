import hypothesis.strategies as st


def _fmt(n, edges):
    lines = [f"{n} {len(edges)}"]
    for x, y, z in edges:
        lines.append(f"{x} {y} {z}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3 1\n1 2 1\n",
    "6 5\n1 2 1\n2 3 2\n1 3 3\n4 5 4\n5 6 5\n",
    "100000 1\n1 100000 100\n",
    "2 1\n1 2 2\n",
    "5 4\n1 2 1\n2 3 1\n3 4 1\n4 5 1\n",
    "6 5\n1 2 2\n1 3 4\n1 4 6\n1 5 8\n1 6 100\n",
    "4 6\n1 2 2\n1 3 2\n1 4 2\n2 3 2\n2 4 2\n3 4 2\n",
    "10 3\n1 10 99\n3 7 1\n2 9 50\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(2, 200))
    vals = draw(st.lists(st.integers(1, 2), min_size=n, max_size=n))
    max_m = min(200, n * (n - 1) // 2)
    pair = st.tuples(st.integers(1, n), st.integers(1, n)).filter(
        lambda t: t[0] != t[1]
    ).map(lambda t: (min(t), max(t)))
    pairs = draw(st.lists(pair, min_size=1, max_size=max_m, unique=True))
    edges = []
    for x, y in pairs:
        parity = (vals[x - 1] + vals[y - 1]) % 2
        k = draw(st.integers(0, 49))
        z = 2 * k + 2 if parity == 0 else 2 * k + 1
        edges.append((x, y, z))
    return _fmt(n, edges)


def inputs():
    return _gen()
