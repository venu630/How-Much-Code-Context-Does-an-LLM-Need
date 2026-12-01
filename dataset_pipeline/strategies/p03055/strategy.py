# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, edges):
    lines = [str(n)] + [f"{a} {b}" for a, b in edges]
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3\n1 2\n2 3\n",
    "6\n1 2\n2 3\n2 4\n4 6\n5 6\n",
    "7\n1 7\n7 4\n3 4\n7 5\n6 3\n2 1\n",
    "1\n",
    "2\n1 2\n",
    _fmt(5, [(1, i) for i in range(2, 6)]),
    _fmt(200, [(i, i + 1) for i in range(1, 200)]),
    _fmt(4, [(1, 2), (2, 3), (3, 4)]),
    _fmt(10, [(1, 2), (2, 3), (3, 4), (4, 5), (1, 6), (2, 7), (3, 8), (4, 9), (5, 10)]),
]


@st.composite
def _tree(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    if n == 1:
        return "1\n"
    mode = draw(st.sampled_from(["random", "path", "random", "star_ish"]))
    parents = []
    for i in range(2, n + 1):
        if mode == "path":
            p = i - 1
        elif mode == "star_ish":
            p = draw(st.integers(min_value=max(1, i - 3), max_value=i - 1))
        else:
            p = draw(st.integers(min_value=1, max_value=i - 1))
        parents.append((p, i))
    perm = draw(st.permutations(list(range(1, n + 1))))
    edges = []
    for p, c in parents:
        a, b = perm[p - 1], perm[c - 1]
        if draw(st.booleans()):
            a, b = b, a
        edges.append((a, b))
    order = draw(st.permutations(list(range(len(edges)))))
    edges = [edges[k] for k in order]
    return _fmt(n, edges)


def inputs():
    return _tree()
