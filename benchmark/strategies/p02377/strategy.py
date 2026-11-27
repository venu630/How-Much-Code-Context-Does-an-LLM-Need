import hypothesis.strategies as st

EXAMPLES = [
    "4 5 2\n0 1 2 1\n0 2 1 2\n1 2 1 1\n1 3 1 3\n2 3 2 1\n",
    "2 1 0\n0 1 5 3\n",
    "2 1 1\n1 0 5 3\n",
    "2 1 1\n0 1 0 7\n",
    "2 1 1000\n0 1 1000 1000\n",
    "3 3 5\n0 1 3 0\n1 2 10 0\n0 2 2 0\n",
    "5 6 7\n0 1 4 2\n0 2 4 5\n1 3 3 1\n2 3 5 1\n3 4 6 10\n1 4 2 100\n",
    "4 3 3\n0 1 5 1\n1 2 5 1\n2 3 2 1\n",
]


@st.composite
def _gen(draw):
    big = draw(st.integers(0, 9))
    if big == 0:
        n = draw(st.integers(2, 100))
    else:
        n = draw(st.integers(2, 12))
    pairs = [(a, b) for a in range(n) for b in range(a + 1, n)]
    total = len(pairs)
    maxE = min(200, total)
    force_chain = draw(st.booleans())
    chosen = {}
    if force_chain:
        for i in range(n - 1):
            chosen[(i, i + 1)] = True  # forward orientation
    idxs = draw(st.lists(st.integers(0, total - 1), min_size=1,
                         max_size=maxE, unique=True))
    for ix in idxs:
        p = pairs[ix]
        if p in chosen:
            continue
        if len(chosen) >= maxE:
            break
        chosen[p] = draw(st.integers(0, 3)) != 0  # bias forward
    edges = []
    cmax = draw(st.sampled_from([5, 20, 1000]))
    dmax = draw(st.sampled_from([0, 10, 1000]))
    for (a, b), fwd in chosen.items():
        u, v = (a, b) if fwd else (b, a)
        c = draw(st.integers(0, cmax))
        d = draw(st.integers(0, dmax))
        edges.append((u, v, c, d))
    order = draw(st.permutations(list(range(len(edges)))))
    edges = [edges[i] for i in order]
    F = draw(st.one_of(st.integers(0, 10), st.integers(1, 1000)))
    lines = ["%d %d %d" % (n, len(edges), F)]
    for u, v, c, d in edges:
        lines.append("%d %d %d %d" % (u, v, c, d))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
