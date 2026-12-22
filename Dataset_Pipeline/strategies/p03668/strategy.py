# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, edges):
    lines = [str(n)] + ["%d %d" % (a, b) for a, b in edges]
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "5\n1 2\n2 3\n2 4\n4 5\n",
    "5\n1 2\n2 3\n1 4\n4 5\n",
    "6\n1 2\n2 4\n5 1\n6 3\n3 2\n",
    "7\n1 2\n3 7\n4 6\n2 3\n2 4\n1 5\n",
    "2\n1 2\n",
    "2\n2 1\n",
    "3\n2 1\n3 1\n",
    _fmt(200, [(i, i + 1) for i in range(1, 200)]),
    _fmt(200, [(1, i) for i in range(2, 201)]),
    _fmt(150, [(i // 2, i) for i in range(2, 151)]),
]


@st.composite
def _tree(draw):
    n = draw(st.one_of(st.integers(2, 10), st.integers(2, 200)))
    kind = draw(st.sampled_from(["random", "path", "star", "caterpillar", "deep"]))
    parents = []
    for i in range(1, n):
        if kind == "random":
            p = draw(st.integers(0, i - 1))
        elif kind == "path":
            p = i - 1
        elif kind == "star":
            p = 0
        elif kind == "caterpillar":
            p = draw(st.sampled_from([max(0, i - 1), max(0, i - 2)]))
        else:
            p = draw(st.integers(max(0, i - 3), i - 1))
        parents.append((p, i))
    perm = draw(st.permutations(list(range(1, n + 1))))
    edges = []
    for p, c in parents:
        a, b = perm[p], perm[c]
        if draw(st.booleans()):
            a, b = b, a
        edges.append((a, b))
    order = draw(st.permutations(list(range(len(edges)))))
    edges = [edges[k] for k in order]
    return _fmt(n, edges)


def inputs():
    return _tree()
