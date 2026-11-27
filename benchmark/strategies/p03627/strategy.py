from hypothesis import strategies as st

EXAMPLES = [
    "6\n3 1 2 4 2 1\n",
    "4\n1 2 3 4\n",
    "10\n3 3 3 3 4 4 4 5 5 5\n",
    "4\n1 1 1 1\n",
    "4\n1000000000 1000000000 1000000000 1000000000\n",
    "5\n7 7 7 7 7\n",
    "6\n5 5 9 9 9 1\n",
    "8\n1000000000 1000000000 999999999 999999999 1 1 2 2\n",
    "7\n2 2 3 3 3 3 1\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        # small value pool -> many repeats
        n = draw(st.integers(4, 30))
        hi = draw(st.integers(1, 8))
        a = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    elif mode == 1:
        # build pairs from a pool, then shuffle
        k = draw(st.integers(1, 10))
        pool = draw(st.lists(st.integers(1, 10**9), min_size=k, max_size=k))
        a = []
        for v in pool:
            c = draw(st.integers(1, 5))
            a.extend([v] * c)
        while len(a) < 4:
            a.append(draw(st.integers(1, 10**9)))
        a = draw(st.permutations(a))
    elif mode == 2:
        # fully random large values, usually 0 answer
        n = draw(st.integers(4, 200))
        a = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    else:
        n = draw(st.integers(4, 200))
        hi = draw(st.integers(1, 100))
        a = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    return f"{len(a)}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()
