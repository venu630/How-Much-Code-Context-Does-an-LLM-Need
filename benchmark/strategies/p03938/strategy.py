import hypothesis.strategies as st


def _fmt(perm):
    return f"{len(perm)}\n{' '.join(map(str, perm))}\n"


EXAMPLES = [
    "2\n1 2\n",
    "2\n2 1\n",
    "3\n3 2 1\n",
    "3\n2 3 1\n",
    "5\n1 3 5 2 4\n",
    "6\n6 1 5 2 4 3\n",
    _fmt(list(range(1, 201))),
    _fmt(list(range(200, 0, -1))),
    _fmt([x for pair in zip(range(1, 101), range(200, 100, -1)) for x in pair]),
]


@st.composite
def _structured(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    kind = draw(st.sampled_from(["id", "rev", "zigzag", "rotate", "swap"]))
    base = list(range(1, n + 1))
    if kind == "id":
        perm = base
    elif kind == "rev":
        perm = base[::-1]
    elif kind == "zigzag":
        lo, hi = 1, n
        perm = []
        turn = draw(st.booleans())
        while lo <= hi:
            if turn:
                perm.append(lo)
                lo += 1
            else:
                perm.append(hi)
                hi -= 1
            turn = not turn
    elif kind == "rotate":
        k = draw(st.integers(min_value=0, max_value=n - 1))
        perm = base[k:] + base[:k]
        if draw(st.booleans()):
            perm = perm[::-1]
    else:
        perm = base[:]
        swaps = draw(st.lists(
            st.tuples(st.integers(0, n - 1), st.integers(0, n - 1)),
            max_size=10))
        for i, j in swaps:
            perm[i], perm[j] = perm[j], perm[i]
    return _fmt(perm)


@st.composite
def _random_perm(draw):
    n = draw(st.one_of(
        st.integers(min_value=2, max_value=8),
        st.integers(min_value=2, max_value=200),
    ))
    perm = draw(st.permutations(list(range(1, n + 1))))
    return _fmt(list(perm))


def inputs():
    return st.one_of(_random_perm(), _structured())
