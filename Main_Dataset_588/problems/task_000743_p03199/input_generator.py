import hypothesis.strategies as st

EXAMPLES = [
    "3 3\n1 1 1\n3 1 0\n2 3 1\n",
    "4 5\n1 3 1\n2 4 0\n2 3 1\n4 2 1\n4 4 1\n",
    "3 5\n1 3 1\n3 3 0\n3 1 0\n2 3 1\n3 2 1\n",
    "4 8\n1 1 1\n1 2 0\n3 2 1\n1 4 0\n2 1 1\n1 3 0\n3 4 1\n4 4 1\n",
    "100000 0\n",
    "2 2\n1 2 0\n2 1 1\n",
    "2 4\n1 1 0\n2 2 1\n1 2 0\n2 1 1\n",
    "4 4\n2 3 0\n3 2 1\n1 2 1\n2 1 0\n",
    "5 9\n1 1 1\n1 2 0\n2 1 1\n2 3 1\n3 2 1\n3 4 0\n4 3 0\n4 4 1\n5 5 0\n",
    "6 7\n4 5 1\n5 4 1\n5 6 0\n6 5 1\n3 4 0\n4 3 0\n6 6 1\n",
]


@st.composite
def _gen(draw):
    big = draw(st.integers(0, 9))
    if big == 0:
        N = draw(st.integers(2, 100000))
    else:
        N = draw(st.integers(2, 40))
    cells = {}
    # adjacent pairs, both orientations -> unite
    k = draw(st.integers(0, min(40, N - 1)))
    for _ in range(k):
        b = draw(st.integers(1, N - 1))
        cells[(b, b + 1)] = draw(st.integers(0, 1))
        cells[(b + 1, b)] = draw(st.integers(0, 1))
    # diagonal
    k = draw(st.integers(0, min(30, N)))
    for _ in range(k):
        a = draw(st.integers(1, N))
        cells[(a, a)] = draw(st.integers(0, 1))
    # distance-2
    if N >= 3:
        k = draw(st.integers(0, 20))
        for _ in range(k):
            b = draw(st.integers(1, N - 2))
            if draw(st.booleans()):
                cells[(b, b + 2)] = draw(st.integers(0, 1))
            else:
                cells[(b + 2, b)] = draw(st.integers(0, 1))
    # random
    k = draw(st.integers(0, 30))
    for _ in range(k):
        a = draw(st.integers(1, N))
        b = draw(st.integers(1, N))
        cells[(a, b)] = draw(st.integers(0, 1))
    items = list(cells.items())
    items = draw(st.permutations(items))
    lines = ["%d %d" % (N, len(items))]
    for (a, b), c in items:
        lines.append("%d %d %d" % (a, b, c))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
