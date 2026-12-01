import hypothesis.strategies as st

EXAMPLES = [
    "3\n10 30 20\n",
    "1\n10\n",
    "10\n5 9 5 9 8 9 3 5 4 3\n",
    "2\n1 1000000000\n",
    "2\n7 7\n",
    "5\n1 2 3 4 5\n",
    "6\n6 5 4 3 2 1\n",
    "200\n" + " ".join(str((i * 7919) % 1000000000 + 1) for i in range(200)) + "\n",
    "150\n" + " ".join(["1000000000"] * 150) + "\n",
    "4\n1 1 2 2\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(2, 30), st.integers(2, 200)))
    mode = draw(st.sampled_from(["small", "large", "sorted", "rev", "equal"]))
    if mode == "small":
        hi = draw(st.integers(1, 10))
        a = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    elif mode == "equal":
        v = draw(st.integers(1, 10**9))
        a = [v] * n
    else:
        a = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
        if mode == "sorted":
            a.sort()
        elif mode == "rev":
            a.sort(reverse=True)
    return f"{n}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
