import hypothesis.strategies as st


def _fmt(n, edges):
    lines = [f"{n} {len(edges)}"]
    for a, b in edges:
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "4 4\n0 1\n0 2\n1 2\n2 3\n",
    "5 4\n0 1\n1 2\n2 3\n3 4\n",
    "1 0\n",
    "2 1\n0 1\n",
    "3 3\n0 1\n2 0\n1 2\n",
    "5 4\n0 1\n0 2\n0 3\n0 4\n",
    "5 4\n4 0\n3 4\n2 3\n1 2\n",
    "7 8\n0 1\n2 0\n1 2\n2 3\n3 4\n4 5\n5 3\n5 6\n",
    _fmt(150, [(i, i + 1) for i in range(149)]),
    _fmt(100, [(0, i) for i in range(1, 100)] + [(i, i + 1) for i in range(1, 99)]),
]


@st.composite
def _graph(draw):
    n = draw(st.integers(min_value=1, max_value=60))
    perm = draw(st.permutations(list(range(n))))
    mode = draw(st.sampled_from(["random", "chain", "star"]))
    edges = []
    seen = set()

    def add(a, b):
        a, b = perm[a], perm[b]
        if a == b:
            return
        key = (min(a, b), max(a, b))
        if key in seen:
            return
        seen.add(key)
        edges.append((a, b))

    for i in range(1, n):
        if mode == "chain":
            p = i - 1
        elif mode == "star":
            p = 0
        else:
            p = draw(st.integers(min_value=0, max_value=i - 1))
        add(p, i)
    if n >= 2:
        extra = draw(st.lists(
            st.tuples(st.integers(0, n - 1), st.integers(0, n - 1)),
            max_size=draw(st.sampled_from([0, 3, 10, 60]))))
        for a, b in extra:
            add(a, b)
    order = draw(st.permutations(list(range(len(edges)))))
    flips = draw(st.lists(st.booleans(), min_size=len(edges), max_size=len(edges)))
    zero_edges = []
    other_edges = []
    for idx, f in zip(order, flips):
        a, b = edges[idx]
        e = (b, a) if f else (a, b)
        if a == 0 or b == 0:
            zero_edges.append(e)
        else:
            other_edges.append(e)
    return _fmt(n, zero_edges + other_edges)


def inputs():
    return _graph()
