# MASK_UNREACHABLE
import hypothesis.strategies as st


def _fmt(n, edges):
    return str(n) + "\n" + "".join(f"{a} {b}\n" for a, b in edges)


@st.composite
def _tree(draw):
    n = draw(st.one_of(st.integers(2, 6), st.integers(2, 40), st.integers(2, 200)))
    shape = draw(st.sampled_from(["random", "path", "star", "deep"]))
    parents = []
    for i in range(2, n + 1):
        if shape == "path":
            p = i - 1
        elif shape == "star":
            p = draw(st.sampled_from([1, 1, 1, max(1, i - 1)]))
        elif shape == "deep":
            lo = max(1, i - 3)
            p = draw(st.integers(lo, i - 1))
        else:
            p = draw(st.integers(1, i - 1))
        parents.append((p, i))
    perm = draw(st.permutations(list(range(1, n + 1))))
    edges = []
    for p, c in parents:
        a, b = perm[p - 1], perm[c - 1]
        if draw(st.booleans()):
            a, b = b, a
        edges.append((a, b))
    edges = draw(st.permutations(edges))
    return _fmt(n, edges)


def inputs():
    return _tree()


EXAMPLES = [
    "3\n1 2\n1 3\n",
    "2\n1 2\n",
    "5\n1 2\n2 3\n3 4\n3 5\n",
    "8\n1 2\n2 3\n3 4\n3 5\n3 6\n6 7\n6 8\n",
    _fmt(200, [(i, i + 1) for i in range(1, 200)]),
    _fmt(200, [(1, i) for i in range(2, 201)]),
    _fmt(200, [(i // 2, i) for i in range(2, 201)]),
    _fmt(150, [(i, i + 1) for i in range(1, 75)] + [((i - 75) + 1, i + 1) for i in range(75, 150)]),
]
