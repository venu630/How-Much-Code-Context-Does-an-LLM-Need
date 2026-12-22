import hypothesis.strategies as st


def _fmt(n, d, edges):
    lines = [f"{n} {len(edges)}", " ".join(map(str, d))]
    for u, v in edges:
        lines.append(f"{u} {v}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "5 5\n3 4 3 5 7\n1 2\n1 3\n3 2\n4 2\n4 5\n",
    "5 7\n1 2 3 4 5\n1 2\n1 3\n1 4\n2 3\n2 5\n3 5\n4 5\n",
    "4 6\n1 1 1 1\n1 2\n1 3\n1 4\n2 3\n2 4\n3 4\n",
    "2 1\n1 1\n1 2\n",
    "2 1\n1 2\n1 2\n",
    "2 1\n1000000000 1000000000\n2 1\n",
    _fmt(200, [7] * 200, [(i, i + 1) for i in range(1, 200)]),
    _fmt(150, [1] + [10 ** 9] * 149, [(1, i) for i in range(2, 151)]),
    _fmt(6, [2, 2, 3, 3, 4, 4], [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (1, 6)]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=60))
    # spanning tree
    edges = set()
    for i in range(2, n + 1):
        p = draw(st.integers(min_value=1, max_value=i - 1))
        edges.add((p, i))
    max_extra = min(n * (n - 1) // 2 - (n - 1), 140)
    extra = draw(st.integers(min_value=0, max_value=max(0, max_extra)))
    for _ in range(extra):
        u = draw(st.integers(min_value=1, max_value=n))
        v = draw(st.integers(min_value=1, max_value=n))
        if u == v:
            continue
        a, b = min(u, v), max(u, v)
        edges.add((a, b))
    # relabel
    perm = draw(st.permutations(list(range(1, n + 1))))
    elist = []
    for (u, v) in edges:
        pu, pv = perm[u - 1], perm[v - 1]
        if draw(st.booleans()):
            pu, pv = pv, pu
        elist.append((pu, pv))
    elist = draw(st.permutations(elist))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        d = draw(st.lists(st.integers(min_value=1, max_value=3), min_size=n, max_size=n))
    elif mode == 1:
        d = draw(st.lists(st.integers(min_value=1, max_value=10), min_size=n, max_size=n))
    elif mode == 2:
        d = draw(st.lists(st.integers(min_value=1, max_value=10 ** 9), min_size=n, max_size=n))
    else:
        c = draw(st.integers(min_value=1, max_value=10 ** 9))
        d = [c] * n
    return _fmt(n, d, list(elist))


def inputs():
    return _gen()
