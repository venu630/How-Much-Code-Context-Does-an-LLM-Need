import hypothesis.strategies as st

EXAMPLES = [
    "4 6\n0 1 2\n1 2 1\n2 3 1\n3 0 1\n0 2 3\n1 3 5\n",
    "6 9\n0 1 1\n0 2 3\n1 2 1\n1 3 7\n2 4 1\n1 4 3\n3 4 1\n3 5 1\n4 5 6\n",
    "1 0\n",
    "2 1\n0 1 0\n",
    "2 1\n1 0 10000\n",
    "5 4\n0 1 3\n0 2 3\n0 3 3\n0 4 3\n",
    "5 10\n0 1 5\n0 2 5\n0 3 5\n0 4 5\n1 2 5\n1 3 5\n1 4 5\n2 3 5\n2 4 5\n3 4 5\n",
    "6 7\n0 1 1\n2 3 1\n4 5 1\n1 2 2\n3 4 2\n0 5 10000\n1 4 0\n",
    "".join(["100 99\n"] + ["%d %d %d\n" % (i, i + 1, (i * 37) % 10001) for i in range(99)]),
]


@st.composite
def _graph(draw):
    n = draw(st.integers(min_value=1, max_value=60))
    small_w = draw(st.booleans())
    wmax = draw(st.sampled_from([0, 1, 3, 10])) if small_w else 10000
    wstrat = st.integers(min_value=0, max_value=wmax)
    perm = draw(st.permutations(list(range(n))))
    edges = set()
    elist = []
    for i in range(1, n):
        p = draw(st.integers(min_value=0, max_value=i - 1))
        a, b = perm[i], perm[p]
        key = (min(a, b), max(a, b))
        edges.add(key)
        if draw(st.booleans()):
            elist.append((a, b))
        else:
            elist.append((b, a))
    max_extra = n * (n - 1) // 2 - (n - 1)
    extra_cap = min(max_extra, 200 - (n - 1))
    if extra_cap > 0:
        k = draw(st.integers(min_value=0, max_value=extra_cap))
        pairs = draw(st.lists(
            st.tuples(st.integers(0, n - 1), st.integers(0, n - 1)),
            min_size=0, max_size=k))
        for a, b in pairs:
            if a == b:
                continue
            key = (min(a, b), max(a, b))
            if key in edges:
                continue
            edges.add(key)
            elist.append((a, b))
    order = draw(st.permutations(list(range(len(elist)))))
    lines = ["%d %d\n" % (n, len(elist))]
    for idx in order:
        a, b = elist[idx]
        w = draw(wstrat)
        lines.append("%d %d %d\n" % (a, b, w))
    return "".join(lines)


def inputs():
    return _graph()
