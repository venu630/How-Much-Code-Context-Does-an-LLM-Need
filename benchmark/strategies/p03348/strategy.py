# MASK_UNREACHABLE
# The reference program always raises TypeError for every valid input (N>=2):
# solve() compares the tuple returned by bfs() with an int, so merge()/calc()
# (the region of interest) can never be executed. N=1 would hit NameError (u),
# and N=0 an IndexError, so no input can run cleanly. Valid trees are generated.
import hypothesis.strategies as st


def _fmt(n, edges):
    lines = [str(n)] + ["%d %d" % (a, b) for a, b in edges]
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "2\n1 2\n",
    "5\n1 2\n2 3\n3 4\n3 5\n",
    "8\n1 2\n2 3\n4 3\n5 4\n6 7\n6 8\n3 6\n",
    "10\n1 2\n2 3\n3 4\n4 5\n5 6\n6 7\n3 8\n5 9\n3 10\n",
    "13\n5 6\n6 4\n2 8\n4 7\n8 9\n3 2\n10 4\n11 10\n2 4\n13 10\n1 8\n12 1\n",
    _fmt(6, [(1, i) for i in range(2, 7)]),
    _fmt(7, [(i, i + 1) for i in range(1, 7)]),
    _fmt(10, [(1, 2), (2, 3), (3, 4), (1, 5), (5, 6), (6, 7), (1, 8), (8, 9), (9, 10)]),
    _fmt(100, [(i, i + 1) for i in range(1, 100)]),
]


@st.composite
def _tree(draw):
    n = draw(st.integers(min_value=2, max_value=100))
    shape = draw(st.sampled_from(["random", "path", "star", "caterpillar", "kary"]))
    parents = []
    if shape == "random":
        for i in range(1, n):
            parents.append(draw(st.integers(min_value=0, max_value=i - 1)))
    elif shape == "path":
        parents = [i - 1 for i in range(1, n)]
    elif shape == "star":
        parents = [0] * (n - 1)
    elif shape == "caterpillar":
        spine = draw(st.integers(min_value=1, max_value=n))
        for i in range(1, n):
            if i < spine:
                parents.append(i - 1)
            else:
                parents.append(draw(st.integers(min_value=0, max_value=spine - 1)))
    else:
        k = draw(st.integers(min_value=2, max_value=4))
        parents = [(i - 1) // k for i in range(1, n)]
    perm = draw(st.permutations(list(range(1, n + 1))))
    edges = []
    for i in range(1, n):
        a, b = perm[i], perm[parents[i - 1]]
        if draw(st.booleans()):
            a, b = b, a
        edges.append((a, b))
    edges = draw(st.permutations(edges))
    return _fmt(n, edges)


def inputs():
    return _tree()
