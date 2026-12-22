import hypothesis.strategies as st

EXAMPLES = [
    "4 3\n1 3 2\n2 4 3\n1 4 6\n",
    "4 2\n1 2 1\n3 4 2\n",
    "10 7\n1 5 18\n3 4 8\n1 3 5\n4 7 10\n5 9 8\n6 10 5\n8 10 3\n",
    "2 1\n1 2 1000000000\n",
    "2 1\n1 2 1\n",
    "5 3\n1 5 100\n1 3 1\n3 5 1\n",
    "6 4\n1 6 1000000000\n1 6 1\n2 5 3\n1 2 7\n",
    "3 2\n1 2 5\n1 2 3\n",
    "200 3\n1 100 1000000000\n50 150 1000000000\n140 200 1000000000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    m = draw(st.integers(min_value=1, max_value=200))
    cmax = draw(st.sampled_from([1, 5, 20, 1000, 10**9]))
    mode = draw(st.sampled_from(["random", "chain", "short"]))
    edges = []
    if mode == "chain":
        # build a covering chain of intervals, then fill with random ones
        pos = 1
        while pos < n and len(edges) < m:
            r = draw(st.integers(min_value=pos + 1, max_value=min(n, pos + 30)))
            l = draw(st.integers(min_value=max(1, pos - 5), max_value=pos))
            c = draw(st.integers(min_value=1, max_value=cmax))
            edges.append((l, r, c))
            pos = r
    while len(edges) < m:
        if mode == "short":
            l = draw(st.integers(min_value=1, max_value=n - 1))
            r = draw(st.integers(min_value=l + 1, max_value=min(n, l + 4)))
        else:
            l = draw(st.integers(min_value=1, max_value=n - 1))
            r = draw(st.integers(min_value=l + 1, max_value=n))
        c = draw(st.integers(min_value=1, max_value=cmax))
        edges.append((l, r, c))
    order = draw(st.permutations(list(range(len(edges)))))
    edges = [edges[i] for i in order]
    lines = ["%d %d" % (n, len(edges))]
    for l, r, c in edges:
        lines.append("%d %d %d" % (l, r, c))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
