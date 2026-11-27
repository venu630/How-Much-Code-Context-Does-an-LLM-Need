import hypothesis.strategies as st


def _fmt(n, edges):
    lines = [str(n)] + ["%d %d" % (a, b) for a, b in edges]
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3\n1 3\n2 3\n",
    "2\n1 2\n",
    "1\n",
    "10\n5 3\n5 7\n8 9\n1 9\n9 10\n8 4\n7 4\n6 10\n7 2\n",
    # path in order
    _fmt(200, [(i, i + 1) for i in range(1, 200)]),
    # star centered at 1
    _fmt(200, [(1, i) for i in range(2, 201)]),
    # star centered at N, reversed orientation
    _fmt(150, [(150, i) for i in range(1, 150)]),
    # zigzag path
    _fmt(6, [(1, 6), (6, 2), (2, 5), (5, 3), (3, 4)]),
]


@st.composite
def _tree(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 30), st.integers(1, 200)))
    if n == 1:
        return "1\n"
    shape = draw(st.sampled_from(["random", "path", "star", "caterpillar"]))
    edges = []
    for i in range(2, n + 1):
        if shape == "random":
            p = draw(st.integers(1, i - 1))
        elif shape == "path":
            p = i - 1
        elif shape == "star":
            p = 1
        else:
            p = draw(st.integers(max(1, i - 2), i - 1))
        edges.append((p, i))
    perm = draw(st.permutations(list(range(1, n + 1))))
    relabel = draw(st.booleans())
    out = []
    for a, b in edges:
        if relabel:
            a, b = perm[a - 1], perm[b - 1]
        if draw(st.booleans()):
            a, b = b, a
        out.append((a, b))
    order = draw(st.permutations(list(range(len(out)))))
    out = [out[k] for k in order]
    return _fmt(n, out)


def inputs():
    return _tree()
