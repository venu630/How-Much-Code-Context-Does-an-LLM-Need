# MASK_UNREACHABLE
import hypothesis.strategies as st


def _fmt(n, m, edges):
    lines = ["%d %d" % (n, m)]
    for x, y in edges:
        lines.append("%d %d" % (x, y))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3 100\n1 2\n2 3\n",
    "4 100\n1 2\n1 3\n1 4\n",
    "1 100\n",
    "10 2\n8 5\n10 8\n6 5\n1 5\n4 8\n2 10\n3 6\n9 2\n1 7\n",
    "2 2\n2 1\n",
    "1 1000000000\n",
    _fmt(200, 1000000000, [(i, i + 1) for i in range(1, 200)]),
    _fmt(200, 999999937, [(1, i) for i in range(2, 201)]),
    _fmt(150, 7, [(i // 2, i) for i in range(2, 151)]),
]


@st.composite
def _tree_input(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 200)))
    m = draw(st.one_of(st.integers(2, 10), st.integers(2, 10**9),
                       st.sampled_from([2, 3, 10**9, 999999937, 1000000000])))
    kind = draw(st.sampled_from(["random", "path", "star", "caterpillar", "binary"]))
    parents = []
    for i in range(1, n):
        if kind == "random":
            p = draw(st.integers(0, i - 1))
        elif kind == "path":
            p = i - 1
        elif kind == "star":
            p = 0
        elif kind == "caterpillar":
            p = i - 1 if i % 2 == 1 else max(0, i - 2)
        else:
            p = (i - 1) // 2
        parents.append((p, i))
    perm = draw(st.permutations(list(range(1, n + 1))))
    edges = []
    for p, c in parents:
        a, b = perm[p], perm[c]
        if draw(st.booleans()):
            a, b = b, a
        edges.append((a, b))
    if edges:
        edges = draw(st.permutations(edges))
    return _fmt(n, m, edges)


def inputs():
    return _tree_input()
