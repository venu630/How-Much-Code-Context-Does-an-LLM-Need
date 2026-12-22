import hypothesis.strategies as st


def _fmt(n, h, edges):
    lines = [f"{n} {len(edges)}", " ".join(map(str, h))]
    for a, b in edges:
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "4 3\n1 2 3 4\n1 3\n2 3\n2 4\n",
    "6 5\n8 6 9 1 2 1\n1 3\n4 2\n4 3\n4 6\n4 6\n",
    "2 1\n5 5\n1 2\n",
    "2 1\n1 1000000000\n2 1\n",
    "3 3\n1 1 1\n1 2\n2 3\n1 3\n",
    "5 4\n1 2 3 4 5\n1 2\n2 3\n3 4\n4 5\n",
    "5 4\n5 4 3 2 1\n1 2\n1 3\n1 4\n1 5\n",
    "3 4\n3 2 1\n1 2\n2 1\n1 2\n2 3\n",
    _fmt(60, list(range(1, 61)), [(i, i + 1) for i in range(1, 60)] + [(1, 60)]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=60))
    m = draw(st.integers(min_value=1, max_value=80))
    mode = draw(st.sampled_from(["small", "large", "perm"]))
    if mode == "small":
        h = draw(st.lists(st.integers(min_value=1, max_value=4), min_size=n, max_size=n))
    elif mode == "large":
        h = draw(st.lists(st.integers(min_value=1, max_value=10**9), min_size=n, max_size=n))
    else:
        h = draw(st.permutations(list(range(1, n + 1))))
    edges = []
    for _ in range(m):
        a = draw(st.integers(min_value=1, max_value=n))
        b = draw(st.integers(min_value=1, max_value=n - 1))
        if b >= a:
            b += 1
        edges.append((a, b))
    return _fmt(n, list(h), edges)


def inputs():
    return _gen()
