import hypothesis.strategies as st


@st.composite
def _graph_input(draw):
    n = draw(st.integers(min_value=2, max_value=60))

    # Spanning tree: vertex i attaches to some earlier vertex, so the graph is connected.
    edges = set()
    for i in range(2, n + 1):
        p = draw(st.integers(min_value=1, max_value=i - 1))
        edges.add((p, i))

    # Extra edges, capped so the total stays at most 200 and every edge is distinct.
    max_total = min(n * (n - 1) // 2, 200)
    extra = draw(st.integers(min_value=0, max_value=max_total - len(edges)))
    pairs = draw(st.lists(
        st.tuples(st.integers(1, n), st.integers(1, n)),
        min_size=0, max_size=extra))
    for a, b in pairs:
        if a == b:
            continue
        u, v = min(a, b), max(a, b)
        if len(edges) >= max_total:
            break
        edges.add((u, v))
    edges = sorted(edges)
    edges = draw(st.permutations(edges))

    # How edge sums are chosen:
    #   0: consistent with positive vertex values (small range)
    #   1: consistent with positive vertex values (large range)
    #   2: consistent, then a few sums perturbed
    #   3: fully random sums
    mode = draw(st.integers(0, 3))
    if mode in (0, 1, 2):
        hi = 5 if mode == 0 else 499999999
        vals = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
        ss = [vals[u - 1] + vals[v - 1] for u, v in edges]
        if mode == 2:
            k = draw(st.integers(0, 3))
            for _ in range(k):
                idx = draw(st.integers(0, len(ss) - 1))
                d = draw(st.integers(-3, 3))
                ss[idx] = min(10**9, max(2, ss[idx] + d))
    else:
        big = draw(st.booleans())
        ss = [draw(st.integers(2, 10**9 if big else 12)) for _ in edges]

    lines = ["%d %d" % (n, len(edges))]
    for (u, v), s in zip(edges, ss):
        lines.append("%d %d %d" % (u, v, s))
    return "\n".join(lines) + "\n"


def inputs():
    return _graph_input()


EXAMPLES = [
    "3 3\n1 2 3\n2 3 5\n1 3 4\n",
    "4 3\n1 2 6\n2 3 7\n3 4 5\n",
    "8 7\n1 2 1000000000\n2 3 2\n3 4 1000000000\n4 5 2\n5 6 1000000000\n6 7 2\n7 8 1000000000\n",
    "2 1\n1 2 2\n",
    "2 1\n1 2 1000000000\n",
    "3 3\n1 2 3\n2 3 3\n1 3 3\n",
    "4 4\n1 2 5\n2 3 5\n3 4 5\n1 4 5\n",
    "5 4\n1 2 10\n1 3 10\n1 4 10\n1 5 10\n",
    "4 6\n1 2 4\n1 3 4\n1 4 4\n2 3 4\n2 4 4\n3 4 4\n",
]
