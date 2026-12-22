import hypothesis.strategies as st


def _fmt(n, edges):
    return str(n) + "\n" + "".join(f"{a} {b}\n" for a, b in edges)


def _path(n):
    return _fmt(n, [(i, i + 1) for i in range(1, n)])


EXAMPLES = [
    "2\n1 2\n",
    "7\n3 6\n1 2\n3 1\n7 4\n5 7\n1 4\n",
    "4\n1 4\n4 2\n2 3\n",
    _path(200),
    _fmt(200, [(1, i) for i in range(2, 201)]),
    _fmt(200, [(200, i) for i in range(1, 200)]),
    _fmt(6, [(1, 2), (2, 3), (3, 6), (1, 4), (6, 5)]),
    "3\n1 3\n2 3\n",
    _fmt(150, [(i, i // 2) for i in range(2, 151)]),
    _fmt(200, [(1, 200)] + [(i, i + 1) for i in range(2, 199)] + [(199, 1)]),
]


@st.composite
def _tree(draw):
    n = draw(st.one_of(st.integers(2, 10), st.integers(2, 200)))
    mode = draw(st.sampled_from(["random", "caterpillar", "pathlike"]))
    parents = []
    for i in range(1, n):
        if mode == "random":
            p = draw(st.integers(0, i - 1))
        elif mode == "caterpillar":
            p = draw(st.integers(max(0, i - 3), i - 1))
        else:
            if draw(st.integers(0, 9)) == 0:
                p = draw(st.integers(0, i - 1))
            else:
                p = i - 1
        parents.append((p, i))
    perm = draw(st.permutations(list(range(1, n + 1))))
    order = draw(st.permutations(list(range(n - 1))))
    flips = draw(st.lists(st.booleans(), min_size=n - 1, max_size=n - 1))
    edges = []
    for k, idx in enumerate(order):
        p, c = parents[idx]
        a, b = perm[p], perm[c]
        if flips[k]:
            a, b = b, a
        edges.append((a, b))
    return _fmt(n, edges)


def inputs():
    return _tree()
