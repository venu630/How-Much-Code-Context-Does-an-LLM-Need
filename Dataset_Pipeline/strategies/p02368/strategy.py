import hypothesis.strategies as st

EXAMPLES = [
    "5 6\n0 1\n1 0\n1 2\n2 4\n4 3\n3 2\n4\n0 1\n0 3\n2 3\n3 4\n",
    "1 0\n1\n0 0\n",
    "1 1\n0 0\n2\n0 0\n0 0\n",
    "3 0\n3\n0 1\n1 2\n2 2\n",
    "4 4\n0 1\n1 2\n2 3\n3 0\n3\n0 3\n1 2\n3 1\n",
    "4 3\n0 1\n1 2\n2 3\n3\n0 3\n3 0\n1 1\n",
    "6 7\n0 1\n1 2\n2 0\n3 4\n4 5\n5 3\n2 3\n4\n0 2\n0 3\n3 5\n5 0\n",
    "3 4\n0 1\n0 1\n1 0\n2 2\n3\n0 1\n1 2\n2 2\n",
]


@st.composite
def _graph(draw):
    n = draw(st.one_of(st.integers(1, 6), st.integers(1, 30), st.integers(1, 200)))
    node = st.integers(0, n - 1)
    edges = []
    mode = draw(st.sampled_from(["random", "cycles", "chain", "empty"]))
    if mode == "empty":
        pass
    elif mode == "random":
        m = draw(st.integers(0, 200))
        edges = draw(st.lists(st.tuples(node, node), min_size=m, max_size=m))
    elif mode == "cycles":
        # several cycles on permuted nodes, plus some cross edges
        perm = draw(st.permutations(list(range(n))))
        k = draw(st.integers(1, max(1, min(n, 10))))
        cuts = sorted(set(draw(st.lists(st.integers(1, n), min_size=0, max_size=k))) | {n})
        prev = 0
        for c in cuts:
            grp = perm[prev:c]
            if len(grp) >= 1:
                for j in range(len(grp)):
                    edges.append((grp[j], grp[(j + 1) % len(grp)]))
            prev = c
        extra = draw(st.lists(st.tuples(node, node), max_size=30))
        edges += extra
        edges = edges[:200]
        edges = draw(st.permutations(edges)) if len(edges) <= 200 else edges
    else:
        for j in range(n - 1):
            edges.append((j, j + 1))
        back = draw(st.lists(st.tuples(node, node), max_size=20))
        edges += back
        edges = edges[:220]
    q = draw(st.integers(1, 100))
    queries = draw(st.lists(st.tuples(node, node), min_size=q, max_size=q))
    lines = ["%d %d" % (n, len(edges))]
    lines += ["%d %d" % e for e in edges]
    lines.append(str(q))
    lines += ["%d %d" % p for p in queries]
    return "\n".join(lines) + "\n"


def inputs():
    return _graph()
