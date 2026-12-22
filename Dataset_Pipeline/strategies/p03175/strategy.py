from hypothesis import strategies as st


def _fmt(n, edges):
    lines = [str(n)] + ["%d %d" % (a, b) for a, b in edges]
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3\n1 2\n2 3\n",
    "4\n1 2\n1 3\n1 4\n",
    "1\n",
    "10\n8 5\n10 8\n6 5\n1 5\n4 8\n2 10\n3 6\n9 2\n1 7\n",
    "2\n2 1\n",
    _fmt(200, [(i, i + 1) for i in range(1, 200)]),
    _fmt(200, [(1, i) for i in range(2, 201)]),
    _fmt(200, [(i, 200) for i in range(1, 200)]),
    _fmt(150, [(i, i + 1) for i in range(1, 75)] + [(i - 75, i) for i in range(76, 151)]),
    _fmt(5, [(5, 4), (4, 3), (3, 2), (2, 1)]),
]


@st.composite
def _tree(draw):
    n = draw(st.one_of(st.just(1), st.integers(2, 10), st.integers(2, 200)))
    if n == 1:
        return "1\n"
    shape = draw(st.sampled_from(["random", "random", "path", "star", "caterpillar", "broom"]))
    parents = []
    for i in range(1, n):
        if shape == "path":
            p = i - 1
        elif shape == "star":
            p = 0
        elif shape == "caterpillar":
            spine = max(1, n // 2)
            if i < spine:
                p = i - 1
            else:
                p = draw(st.integers(0, spine - 1))
        elif shape == "broom":
            h = max(1, n // 3)
            p = i - 1 if i < h else h - 1
        else:
            p = draw(st.integers(max(0, i - draw(st.integers(1, i))), i - 1))
        parents.append((p, i))
    perm = draw(st.permutations(list(range(1, n + 1))))
    edges = []
    for p, c in parents:
        a, b = perm[p], perm[c]
        if draw(st.booleans()):
            a, b = b, a
        edges.append((a, b))
    edges = draw(st.permutations(edges))
    return _fmt(n, edges)


def inputs():
    return _tree()
