import hypothesis.strategies as st


def _fmt(n, edges, ops):
    lines = [f"{n} {len(ops)}"]
    for a, b in edges:
        lines.append(f"{min(a, b)} {max(a, b)}")
    for p, x in ops:
        lines.append(f"{p} {x}")
    return "\n".join(lines) + "\n"


def _rev_chain(n):
    # 1-n, n-(n-1), ..., 3-2 : heavy deferral
    edges = [(1, n)]
    for k in range(n, 2, -1):
        edges.append((k - 1, k))
    return edges


EXAMPLES = [
    "4 3\n1 2\n2 3\n2 4\n2 10\n1 100\n3 1\n",
    "6 2\n1 2\n1 3\n2 4\n3 6\n2 5\n1 10\n1 10\n",
    "4 2\n1 4\n2 3\n3 4\n2 5\n4 7\n",
    "2 1\n1 2\n2 10000\n",
    _fmt(10, _rev_chain(10), [(2, 3), (10, 5), (1, 1), (5, 10000)]),
    _fmt(200, _rev_chain(200), [(i % 200 + 1, 10000) for i in range(200)]),
    _fmt(150, [(1, i) for i in range(2, 151)], [(1, 10000)] * 3 + [(150, 1)]),
    _fmt(7, [(1, 7), (2, 6), (3, 5), (4, 5), (5, 6), (6, 7)], [(4, 9), (7, 3), (6, 2)]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.sampled_from(["random", "random", "chain", "star", "revchain", "caterpillar"]))
    if mode == "revchain":
        edges = _rev_chain(n) if n >= 3 else [(1, 2)]
    else:
        parents = []
        for i in range(1, n):
            if mode == "random":
                p = draw(st.integers(min_value=0, max_value=i - 1))
            elif mode == "chain":
                p = i - 1
            elif mode == "star":
                p = 0
            else:
                p = i - 1 if i % 2 == 1 else max(0, i - 2)
            parents.append(p)
        perm = draw(st.permutations(list(range(2, n + 1))))
        label = [1] + list(perm)
        edges = [(label[parents[i - 1]], label[i]) for i in range(1, n)]
        order = draw(st.permutations(list(range(n - 1))))
        edges = [edges[k] for k in order]
    q = draw(st.integers(min_value=1, max_value=200))
    ops = draw(st.lists(
        st.tuples(st.integers(min_value=1, max_value=n),
                  st.one_of(st.integers(min_value=1, max_value=10000), st.just(10000), st.just(1))),
        min_size=q, max_size=q))
    return _fmt(n, edges, ops)


def inputs():
    return _gen()
