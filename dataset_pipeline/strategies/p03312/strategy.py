import hypothesis.strategies as st

EXAMPLES = [
    "5\n3 2 4 1 2\n",
    "10\n10 71 84 33 6 47 23 25 52 64\n",
    "7\n1 2 3 1000000000 4 5 6\n",
    "4\n1 1 1 1\n",
    "4\n1000000000 1 1 1000000000\n",
    "6\n1000000000 1 1 1 1 1\n",
    "6\n1 1 1 1 1 1000000000\n",
    "8\n1 2 3 4 5 6 7 8\n",
    "200\n" + " ".join(["1000000000"] * 200) + "\n",
    "12\n5 5 5 5 5 5 5 5 5 5 5 5\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(4, 200))
    mode = draw(st.sampled_from(["small", "big", "mixed", "spiky", "equal"]))
    if mode == "small":
        a = draw(st.lists(st.integers(1, 10), min_size=n, max_size=n))
    elif mode == "big":
        a = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    elif mode == "mixed":
        a = draw(st.lists(st.one_of(st.integers(1, 5), st.integers(10**8, 10**9)),
                          min_size=n, max_size=n))
    elif mode == "spiky":
        a = draw(st.lists(st.integers(1, 100), min_size=n, max_size=n))
        k = draw(st.integers(1, 4))
        for _ in range(k):
            idx = draw(st.integers(0, n - 1))
            a[idx] = draw(st.integers(10**6, 10**9))
    else:
        v = draw(st.integers(1, 10**9))
        a = [v] * n
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()
