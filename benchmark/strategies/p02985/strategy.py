import hypothesis.strategies as st


@st.composite
def _tree_input(draw):
    # Mostly n >= 3, so set_root (the region of interest) runs.
    choice = draw(st.integers(0, 9))
    if choice == 0:
        n = draw(st.integers(1, 2))
    elif choice <= 5:
        n = draw(st.integers(3, 12))
    else:
        n = draw(st.integers(3, 200))

    kc = draw(st.integers(0, 4))
    if kc == 0:
        k = draw(st.integers(1, 4))
    elif kc == 1:
        k = 100000
    elif kc == 2:
        k = draw(st.integers(1, 100000))
    else:
        k = draw(st.integers(1, 30))

    shape = draw(st.sampled_from(["random", "path", "star", "caterpillar", "binary"]))
    parents = []
    for i in range(1, n):
        if shape == "path":
            p = i - 1
        elif shape == "star":
            p = 0
        elif shape == "binary":
            p = (i - 1) // 2
        elif shape == "caterpillar":
            p = draw(st.integers(max(0, i - 2), i - 1))
        else:
            p = draw(st.integers(0, i - 1))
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

    lines = [f"{n} {k}"] + [f"{a} {b}" for a, b in edges]
    return "\n".join(lines) + "\n"


def inputs():
    return _tree_input()


EXAMPLES = [
    "4 3\n1 2\n2 3\n3 4\n",
    "1 5\n",
    "2 1\n2 1\n",
    "3 2\n1 2\n1 3\n",
    "5 4\n1 2\n1 3\n1 4\n1 5\n",
    "6 100000\n3 1\n2 3\n4 2\n5 3\n6 5\n",
    "7 1\n1 2\n2 3\n2 4\n4 5\n4 6\n6 7\n",
    "16 22\n12 1\n3 1\n4 16\n7 12\n6 2\n2 15\n5 16\n14 16\n10 11\n3 10\n3 13\n8 6\n16 8\n9 12\n4 3\n",
    "10 3\n1 2\n2 3\n3 4\n4 5\n5 6\n6 7\n7 8\n8 9\n9 10\n",
]
