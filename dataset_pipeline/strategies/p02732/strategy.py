import hypothesis.strategies as st

EXAMPLES = [
    "5\n1 1 2 1 2\n",
    "4\n1 2 3 4\n",
    "5\n3 3 3 3 3\n",
    "8\n1 2 1 4 2 1 4 1\n",
    "3\n1 1 1\n",
    "3\n1 2 3\n",
    "3\n2 2 1\n",
    "200\n" + " ".join(str(i % 7 + 1) for i in range(200)) + "\n",
    "200\n" + " ".join(str(i + 1) for i in range(200)) + "\n",
    "150\n" + " ".join("150" if i % 2 else "1" for i in range(150)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=3, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        # full range of values
        a = draw(st.lists(st.integers(1, n), min_size=n, max_size=n))
    elif mode == 1:
        # few distinct values, many duplicates
        k = draw(st.integers(1, min(n, 5)))
        a = draw(st.lists(st.integers(1, k), min_size=n, max_size=n))
    elif mode == 2:
        # distinct-ish: a permutation-like sequence
        a = draw(st.permutations(list(range(1, n + 1))))
        a = list(a)
    else:
        # all equal values, sampled from the full range
        v = draw(st.integers(1, n))
        a = [v] * n
        # optionally replace a few
        m = draw(st.integers(0, 3))
        for _ in range(m):
            i = draw(st.integers(0, n - 1))
            a[i] = draw(st.integers(1, n))
    return f"{n}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
