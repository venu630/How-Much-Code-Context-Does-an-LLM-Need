import hypothesis.strategies as st


def _fmt(n, edges):
    lines = [str(n)]
    for a, b in edges:
        if a > b:
            a, b = b, a
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


def _rev_path(n):
    edges = [(i, i + 1) for i in range(1, n)]
    return _fmt(n, edges[::-1])


def _binary_rev(n):
    edges = [(i // 2, i) for i in range(2, n + 1)]
    return _fmt(n, edges[::-1])


EXAMPLES = [
    "3\n1 2\n2 3\n",
    "2\n1 2\n",
    "3\n2 3\n1 2\n",
    "8\n1 2\n2 3\n2 4\n2 5\n4 7\n5 6\n6 8\n",
    "6\n1 2\n1 3\n1 4\n1 5\n1 6\n",
    "8\n6 8\n5 6\n4 7\n2 5\n2 4\n2 3\n1 2\n",
    _rev_path(200),
    _binary_rev(200),
    "6\n2 6\n2 5\n2 4\n2 3\n1 2\n",
]


@st.composite
def _tree(draw):
    n = draw(st.one_of(st.integers(2, 10), st.integers(2, 200)))
    shape = draw(st.sampled_from(["random", "path", "star", "deep", "caterpillar"]))
    parents = []
    for i in range(1, n):
        if shape == "path":
            p = i - 1
        elif shape == "star":
            p = draw(st.sampled_from([0, 1])) if i > 1 else 0
        elif shape == "deep":
            p = draw(st.integers(max(0, i - 3), i - 1))
        elif shape == "caterpillar":
            p = draw(st.integers(max(0, i - 2), i - 1))
        else:
            p = draw(st.integers(0, i - 1))
        parents.append((p, i))
    # labeling
    label_mode = draw(st.sampled_from(["identity", "perm", "perm"]))
    if label_mode == "identity":
        lab = list(range(1, n + 1))
    else:
        lab = draw(st.permutations(list(range(1, n + 1))))
    edges = [(lab[p], lab[c]) for p, c in parents]
    order = draw(st.sampled_from(["reverse", "shuffle", "shuffle", "forward"]))
    if order == "reverse":
        edges = edges[::-1]
    elif order == "shuffle":
        edges = list(draw(st.permutations(edges)))
    return _fmt(n, edges)


def inputs():
    return _tree()
