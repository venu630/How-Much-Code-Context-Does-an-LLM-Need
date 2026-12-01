import hypothesis.strategies as st


def _fmt(n, sets):
    lines = [str(n)]
    for s in sets:
        lines.append(" ".join([str(len(s))] + [str(x) for x in s]))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "5\n2 1 2\n3 1 2 3\n3 3 4 5\n2 4 5\n",
    "6\n3 1 2 3\n3 2 3 4\n3 1 3 4\n3 1 2 4\n3 4 5 6\n",
    "10\n5 1 2 3 4 5\n5 2 3 4 5 6\n5 3 4 5 6 7\n5 4 5 6 7 8\n5 5 6 7 8 9\n5 6 7 8 9 10\n5 7 8 9 10 1\n5 8 9 10 1 2\n5 9 10 1 2 3\n",
    "2\n2 1 2\n",
    "2\n2 2 1\n",
    _fmt(3, [[1, 2], [1, 2]]),
    _fmt(100, [[i, i + 1] for i in range(1, 100)]),
    _fmt(60, [[1, i] for i in range(2, 61)]),
    _fmt(8, [[1, 2, 3, 4, 5, 6, 7, 8] for _ in range(7)]),
    _fmt(6, [[2, 3], [3, 4, 5], [4, 5, 6], [5, 6, 2], [6, 2, 3]]),
]


@st.composite
def _tree_based(draw):
    n = draw(st.integers(2, 40))
    perm = draw(st.permutations(list(range(1, n + 1))))
    edges = []
    for i in range(1, n):
        p = draw(st.integers(0, i - 1))
        edges.append((perm[p], perm[i]))
    sets = []
    for (a, b) in edges:
        extra_k = draw(st.integers(0, min(4, n - 2)))
        extras = draw(st.lists(st.integers(1, n), min_size=extra_k, max_size=extra_k))
        s = [a, b]
        for x in extras:
            if x not in s:
                s.append(x)
        s = draw(st.permutations(s))
        sets.append(list(s))
    sets = draw(st.permutations(sets))
    return _fmt(n, list(sets))


@st.composite
def _random_sets(draw):
    n = draw(st.integers(2, 30))
    sets = []
    for _ in range(n - 1):
        k = draw(st.integers(2, min(n, 6)))
        s = draw(st.lists(st.integers(1, n), min_size=k, max_size=k, unique=True))
        sets.append(s)
    return _fmt(n, sets)


@st.composite
def _dense_same(draw):
    n = draw(st.integers(3, 15))
    k = draw(st.integers(2, n))
    s = draw(st.lists(st.integers(1, n), min_size=k, max_size=k, unique=True))
    sets = [list(draw(st.permutations(s))) for _ in range(n - 1)]
    return _fmt(n, sets)


def inputs():
    return st.one_of(_tree_based(), _tree_based(), _random_sets(), _dense_same())
