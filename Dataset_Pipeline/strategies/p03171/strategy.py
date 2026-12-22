import hypothesis.strategies as st

EXAMPLES = [
    "4\n10 80 90 30\n",
    "3\n10 100 10\n",
    "1\n10\n",
    "10\n1000000000 1 1000000000 1 1000000000 1 1000000000 1 1000000000 1\n",
    "6\n4 2 9 7 1 5\n",
    "2\n1 1\n",
    "1\n1000000000\n",
    "16\n" + " ".join(["1000000000"] * 16) + "\n",
    "18\n" + " ".join(str((i * 7919) % 1000000000 + 1) for i in range(18)) + "\n",
    "5\n1 2 3 4 5\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=16))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        vals = draw(st.lists(st.integers(1, 10), min_size=n, max_size=n))
    elif mode == 1:
        vals = draw(st.lists(st.sampled_from([1, 1000000000]), min_size=n, max_size=n))
    else:
        vals = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, vals))}\n"


def inputs():
    return _gen()
