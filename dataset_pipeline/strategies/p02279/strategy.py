import hypothesis.strategies as st


def _build(n, labels, parents, line_order):
    # labels[i] is the node ID of the i-th created node; parents[i] is an index < i (for i >= 1)
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parents[i]].append(i)
    lines = [str(n)]
    for idx in line_order:
        ch = [labels[c] for c in children[idx]]
        parts = [str(labels[idx]), str(len(ch))] + [str(c) for c in ch]
        lines.append(" ".join(parts))
    return "\n".join(lines) + "\n"


@st.composite
def _tree(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 30), st.integers(1, 200)))
    labels = draw(st.permutations(list(range(n))))
    shape = draw(st.sampled_from(["random", "random", "chain", "star", "wide", "deep"]))
    parents = [0] * n
    for i in range(1, n):
        if shape == "chain":
            parents[i] = i - 1
        elif shape == "star":
            parents[i] = 0
        elif shape == "wide":
            parents[i] = draw(st.integers(0, min(i - 1, 3)))
        elif shape == "deep":
            parents[i] = draw(st.integers(max(0, i - 3), i - 1))
        else:
            parents[i] = draw(st.integers(0, i - 1))
    line_order = draw(st.permutations(list(range(n))))
    return _build(n, labels, parents, line_order)


def inputs():
    return _tree()


EXAMPLES = [
    "13\n0 3 1 4 10\n1 2 2 3\n2 0\n3 0\n4 3 5 6 7\n5 0\n6 0\n7 2 8 9\n8 0\n9 0\n10 2 11 12\n11 0\n12 0\n",
    "4\n1 3 3 2 0\n0 0\n3 0\n2 0\n",
    "1\n0 0\n",
    "2\n1 1 0\n0 0\n",
    "5\n0 1 1\n1 1 2\n2 1 3\n3 1 4\n4 0\n",
    "6\n5 5 4 3 2 1 0\n0 0\n1 0\n2 0\n3 0\n4 0\n",
    "7\n3 0\n6 2 2 4\n2 2 0 3\n4 1 5\n0 0\n5 1 1\n1 0\n",
]
