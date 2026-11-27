import hypothesis.strategies as st


def _fmt(n, colors, edges):
    lines = [str(n), " ".join(map(str, colors))]
    for a, b in edges:
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


@st.composite
def _tree_input(draw):
    n = draw(st.one_of(st.integers(1, 6), st.integers(1, 30), st.integers(1, 200)))
    shape = draw(st.sampled_from(["random", "path", "star", "caterpillar"]))
    parents = []
    for v in range(1, n):
        if shape == "random":
            p = draw(st.integers(0, v - 1))
        elif shape == "path":
            p = v - 1
        elif shape == "star":
            p = 0
        else:
            p = v - 1 if v % 2 == 1 else max(0, v - 2)
        parents.append((p, v))
    perm = draw(st.permutations(list(range(1, n + 1))))
    edges = []
    for p, v in parents:
        a, b = perm[p], perm[v]
        if draw(st.booleans()):
            a, b = b, a
        edges.append((a, b))
    edges = draw(st.permutations(edges)) if edges else []
    cmode = draw(st.sampled_from(["few", "distinct", "single", "any", "alt"]))
    if cmode == "few":
        k = draw(st.integers(1, min(n, 3)))
        cset = draw(st.lists(st.integers(1, n), min_size=k, max_size=k))
        colors = [draw(st.sampled_from(cset)) for _ in range(n)]
    elif cmode == "distinct":
        colors = list(draw(st.permutations(list(range(1, n + 1)))))
    elif cmode == "single":
        x = draw(st.integers(1, n))
        colors = [x] * n
    elif cmode == "alt":
        x = draw(st.integers(1, n))
        y = draw(st.integers(1, n))
        colors = [x if i % 2 == 0 else y for i in range(n)]
    else:
        colors = draw(st.lists(st.integers(1, n), min_size=n, max_size=n))
    return _fmt(n, colors, edges)


def inputs():
    return _tree_input()


EXAMPLES = [
    "3\n1 2 1\n1 2\n2 3\n",
    "1\n1\n",
    "2\n1 2\n1 2\n",
    "5\n1 2 3 4 5\n1 2\n2 3\n3 4\n3 5\n",
    "8\n2 7 2 5 4 1 7 5\n3 1\n1 2\n2 7\n4 5\n5 6\n6 8\n7 8\n",
    _fmt(6, [1, 1, 1, 1, 1, 1], [(1, 2), (1, 3), (1, 4), (1, 5), (1, 6)]),
    _fmt(10, [i % 2 + 1 for i in range(10)], [(i, i + 1) for i in range(1, 10)]),
    _fmt(7, [3, 3, 2, 3, 2, 3, 3], [(2, 1), (3, 2), (4, 2), (5, 4), (6, 5), (7, 5)]),
    _fmt(200, list(range(200, 0, -1)), [(i, (i // 2) if i > 1 else 1) for i in range(2, 201)]),
]
