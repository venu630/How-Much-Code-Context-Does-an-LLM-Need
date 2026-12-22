import hypothesis.strategies as st


def _fmt(n, k, p):
    return f"{n} {k}\n" + " ".join(map(str, p)) + "\n"


EXAMPLES = [
    "5 3\n0 2 1 4 3\n",
    "4 4\n0 1 2 3\n",
    "10 4\n2 0 1 3 7 5 4 6 8 9\n",
    "2 2\n1 0\n",
    "3 2\n2 1 0\n",
    "3 2\n0 1 2\n",
    _fmt(200, 2, list(range(199, -1, -1))),
    _fmt(200, 7, list(range(200))),
    _fmt(200, 50, [i ^ 1 for i in range(200)]),
    _fmt(150, 10, [(i * 37) % 150 for i in range(150)]),
]


@st.composite
def _perm(draw, n):
    mode = draw(st.integers(0, 5))
    if mode == 0:
        return draw(st.permutations(list(range(n))))
    if mode == 1:
        return list(range(n))
    if mode == 2:
        return list(range(n - 1, -1, -1))
    if mode == 3:
        p = list(range(n))
        swaps = draw(st.lists(st.tuples(st.integers(0, n - 1), st.integers(0, n - 1)), max_size=5))
        for a, b in swaps:
            p[a], p[b] = p[b], p[a]
        return p
    if mode == 4:
        # adjacent swaps sparse
        p = list(range(n))
        idx = draw(st.lists(st.integers(0, n - 2), max_size=n // 2 + 1))
        for a in idx:
            p[a], p[a + 1] = p[a + 1], p[a]
        return p
    # shuffled sorted blocks
    p = list(range(n))
    i = 0
    res = []
    blocks = []
    while i < n:
        L = draw(st.integers(1, max(1, min(n - i, 20))))
        blocks.append(p[i:i + L])
        i += L
    order = draw(st.permutations(list(range(len(blocks)))))
    for o in order:
        res.extend(blocks[o])
    return res


@st.composite
def _inp(draw):
    n = draw(st.one_of(st.integers(2, 12), st.integers(2, 200)))
    if n >= 3 and draw(st.integers(0, 9)) > 0:
        k = draw(st.one_of(st.integers(2, min(n - 1, 6)), st.integers(2, n - 1)))
    else:
        k = draw(st.integers(2, n))
    p = draw(_perm(n))
    return _fmt(n, k, p)


def inputs():
    return _inp()
