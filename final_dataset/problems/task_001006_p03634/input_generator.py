import hypothesis.strategies as st

def _fmt(n, edges, k, queries):
    lines = [str(n)]
    for a, b, c in edges:
        lines.append(f"{a} {b} {c}")
    lines.append(f"{len(queries)} {k}")
    for x, y in queries:
        lines.append(f"{x} {y}")
    return "\n".join(lines) + "\n"

@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=3, max_value=150))
    parents = [draw(st.integers(min_value=1, max_value=i - 1)) for i in range(2, n + 1)]
    perm = draw(st.permutations(list(range(1, n + 1))))
    wmode = draw(st.sampled_from(["small", "big", "max", "mix"]))
    edges = []
    for idx, p in enumerate(parents):
        child = idx + 2
        if wmode == "small":
            c = draw(st.integers(1, 10))
        elif wmode == "big":
            c = draw(st.integers(1, 10**9))
        elif wmode == "max":
            c = 10**9
        else:
            c = draw(st.sampled_from([1, 2, 10**9, 10**9 - 1, 12345]))
        a, b = perm[p - 1], perm[child - 1]
        if draw(st.booleans()):
            a, b = b, a
        edges.append((a, b, c))
    k = draw(st.integers(1, n))
    others = [v for v in range(1, n + 1) if v != k]
    q = draw(st.integers(1, 100))
    queries = []
    for _ in range(q):
        x = draw(st.sampled_from(others))
        y = draw(st.sampled_from([v for v in others if v != x]))
        queries.append((x, y))
    return _fmt(n, edges, k, queries)

def inputs():
    return _gen()

EXAMPLES = [
    "5\n1 2 1\n1 3 1\n2 4 1\n3 5 1\n3 1\n2 4\n2 3\n4 5\n",
    "7\n1 2 1\n1 3 3\n1 4 5\n1 5 7\n1 6 9\n1 7 11\n3 2\n1 3\n4 5\n6 7\n",
    "10\n1 2 1000000000\n2 3 1000000000\n3 4 1000000000\n4 5 1000000000\n5 6 1000000000\n6 7 1000000000\n7 8 1000000000\n8 9 1000000000\n9 10 1000000000\n1 1\n9 10\n",
    "3\n1 2 1\n2 3 1\n2 2\n1 3\n3 1\n",
    "3\n3 1 1000000000\n2 1 1000000000\n1 3\n1 2\n",
    _fmt(200, [(i, i + 1, 10**9) for i in range(1, 200)], 1, [(199, 200), (2, 200), (100, 50)]),
    _fmt(50, [(1, i, i) for i in range(2, 51)], 1, [(i, i + 1) for i in range(2, 50)]),
    "4\n1 2 5\n2 3 5\n3 4 5\n3 4\n1 2\n2 1\n1 3\n",
    _fmt(6, [(2, 1, 7), (3, 2, 1), (4, 2, 9), (5, 4, 3), (6, 1, 2)], 6, [(5, 3)] * 5),
]
