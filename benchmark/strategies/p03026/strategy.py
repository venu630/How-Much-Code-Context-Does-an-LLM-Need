import hypothesis.strategies as st


def _fmt(n, edges, c):
    lines = [str(n)]
    for a, b in edges:
        lines.append(f"{a} {b}")
    lines.append(" ".join(map(str, c)))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "1\n7\n",
    "2\n1 2\n5 5\n",
    "2\n2 1\n1 100000\n",
    "5\n1 2\n2 3\n3 4\n4 5\n1 2 3 4 5\n",
    "5\n1 2\n1 3\n1 4\n1 5\n3141 59 26 53 59\n",
    _fmt(200, [(i, i + 1) for i in range(1, 200)], [(i * 7919) % 100000 + 1 for i in range(200)]),
    _fmt(200, [(1, i) for i in range(2, 201)], [100000] * 200),
    _fmt(150, [(i // 2, i) for i in range(2, 151)], [(i % 5) + 1 for i in range(150)]),
    _fmt(7, [(3, 1), (1, 2), (2, 7), (7, 4), (2, 5), (5, 6)], [10, 1, 10, 3, 3, 100000, 2]),
]


@st.composite
def _tree_input(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 60), st.integers(1, 200)))
    shape = draw(st.sampled_from(["random", "path", "star", "caterpillar", "random"]))
    parents = []
    for i in range(1, n):
        if shape == "path":
            p = i - 1
        elif shape == "star":
            p = 0
        elif shape == "caterpillar":
            p = draw(st.sampled_from([i - 1, max(0, i - 2)]))
        else:
            p = draw(st.integers(0, i - 1))
        parents.append((p, i))
    perm = draw(st.permutations(list(range(1, n + 1))))
    edges = []
    for p, i in parents:
        a, b = perm[p], perm[i]
        if draw(st.booleans()):
            a, b = b, a
        edges.append((a, b))
    if edges:
        edges = draw(st.permutations(edges))
    hi = draw(st.sampled_from([1, 3, 10, 100000]))
    c = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    return _fmt(n, edges, c)


def inputs():
    return _tree_input()
