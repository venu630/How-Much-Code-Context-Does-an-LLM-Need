# MASK_UNREACHABLE
import hypothesis.strategies as st


def _fmt(n, edges):
    return str(n) + "\n" + "".join(f"{a} {b}\n" for a, b in edges)


EXAMPLES = [
    "3\n1 2\n2 3\n",
    "2\n1 2\n",
    "2\n2 1\n",
    "4\n1 2\n2 3\n3 4\n",
    "4\n1 2\n1 3\n1 4\n",
    "7\n4 7\n3 1\n2 6\n5 2\n7 1\n2 7\n",
    _fmt(100, [(i, i + 1) for i in range(1, 100)]),
    _fmt(100, [(1, i) for i in range(2, 101)]),
    _fmt(15, [(i // 2, i) for i in range(2, 16)]),
]


@st.composite
def _tree(draw):
    n = draw(st.one_of(st.integers(2, 10), st.integers(2, 120)))
    shape = draw(st.sampled_from(["random", "path", "star", "caterpillar", "binary", "deep"]))
    parents = []
    for i in range(2, n + 1):
        if shape == "random":
            p = draw(st.integers(1, i - 1))
        elif shape == "path":
            p = i - 1
        elif shape == "star":
            p = 1
        elif shape == "caterpillar":
            if i <= max(2, n // 2):
                p = i - 1
            else:
                p = draw(st.integers(1, max(1, n // 2)))
        elif shape == "binary":
            p = i // 2
        else:
            p = draw(st.integers(max(1, i - 3), i - 1))
        parents.append((p, i))
    relabel = draw(st.booleans())
    if relabel:
        perm = draw(st.permutations(list(range(1, n + 1))))
        mp = {i + 1: perm[i] for i in range(n)}
    else:
        mp = {i: i for i in range(1, n + 1)}
    edges = []
    for p, c in parents:
        a, b = mp[p], mp[c]
        if draw(st.booleans()):
            a, b = b, a
        edges.append((a, b))
    if draw(st.booleans()):
        edges = draw(st.permutations(edges))
    return _fmt(n, edges)


def inputs():
    return _tree()
