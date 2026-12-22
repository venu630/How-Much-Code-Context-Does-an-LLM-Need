from hypothesis import strategies as st

EXAMPLES = [
    "2\n1 2\n",
    "3\n1 2\n1 3\n",
    "4\n1 2\n2 3\n2 4\n",
    "4\n1 2\n2 4\n4 3\n",
    "5\n1 2\n1 3\n1 4\n1 5\n",
    "6\n1 2\n2 3\n3 4\n4 5\n5 6\n",
    "7\n1 5\n5 3\n1 7\n7 2\n7 4\n3 6\n",
    "8\n3 8\n1 3\n1 2\n2 4\n4 5\n4 6\n6 7\n",
]


@st.composite
def _inputs(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    shape = draw(st.sampled_from(["random", "path", "star", "caterpillar"]))
    parents = []
    for i in range(2, n + 1):
        if shape == "path":
            p = i - 1
        elif shape == "star":
            p = 1
        elif shape == "caterpillar":
            p = draw(st.integers(min_value=max(1, i - 2), max_value=i - 1))
        else:
            p = draw(st.integers(min_value=1, max_value=i - 1))
        parents.append((p, i))
    # relabel vertices 2..n with a permutation, keep 1 as root
    perm = draw(st.permutations(list(range(2, n + 1))))
    mapping = {1: 1}
    for idx, v in enumerate(range(2, n + 1)):
        mapping[v] = perm[idx]
    edges = [(mapping[p], mapping[c]) for p, c in parents]
    edges = draw(st.permutations(edges))
    lines = [str(n)] + ["%d %d" % (s, t) for s, t in edges]
    return "\n".join(lines) + "\n"


def inputs():
    return _inputs()
