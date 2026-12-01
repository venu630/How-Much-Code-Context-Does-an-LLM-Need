import hypothesis.strategies as st

EXAMPLES = [
    "4\n1 4 6 3\n",
    "2\n1000000000 1\n",
    "5\n1 1 1 1 1\n",
    "2\n1 1\n",
    "3\n5 2 9\n",
    "100\n" + " ".join(str(i) for i in range(1, 101)) + "\n",
    "100\n" + " ".join(str(10**9 - i) for i in range(100)) + "\n",
    "100\n" + " ".join(str(1 if i % 2 == 0 else 10**9) for i in range(100)) + "\n",
    "7\n3 1 4 1 5 9 2\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 5), st.integers(2, 100), st.just(100)))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        vals = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    elif mode == 1:
        vals = draw(st.lists(st.integers(1, 10), min_size=n, max_size=n))
    elif mode == 2:
        vals = draw(st.lists(st.sampled_from([1, 10**9]), min_size=n, max_size=n))
    else:
        base = draw(st.integers(1, 10**9 - 200))
        vals = [base + i for i in range(n)]
        if draw(st.booleans()):
            vals = vals[::-1]
    return f"{n}\n{' '.join(map(str, vals))}\n"


def inputs():
    return _gen()
