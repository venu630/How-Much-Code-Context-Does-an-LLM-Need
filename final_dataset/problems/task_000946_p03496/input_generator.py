import hypothesis.strategies as st

EXAMPLES = [
    "3\n-2 5 -1\n",
    "2\n-1 -3\n",
    "5\n0 0 0 0 0\n",
    "2\n1000000 -1000000\n",
    "2\n-1000000 1000000\n",
    "4\n5 -5 3 -3\n",
    "50\n" + " ".join(str((-1) ** i * (1000000 - i * 1000)) for i in range(50)) + "\n",
    "6\n1 2 3 4 5 6\n",
    "3\n-7 -7 -7\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(2, 50))
    mode = draw(st.integers(0, 5))
    if mode == 0:
        a = draw(st.lists(st.integers(-10**6, 10**6), min_size=n, max_size=n))
    elif mode == 1:
        a = draw(st.lists(st.integers(-5, 5), min_size=n, max_size=n))
    elif mode == 2:
        a = draw(st.lists(st.integers(0, 10**6), min_size=n, max_size=n))
    elif mode == 3:
        a = draw(st.lists(st.integers(-10**6, 0), min_size=n, max_size=n))
    elif mode == 4:
        v = draw(st.integers(0, 10**6))
        a = draw(st.lists(st.sampled_from([v, -v]), min_size=n, max_size=n))
    else:
        v = draw(st.integers(-10**6, 10**6))
        a = [v] * n
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()
