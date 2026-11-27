from hypothesis import strategies as st

EXAMPLES = [
    "4\n10 30 40 20\n",
    "2\n10 10\n",
    "6\n30 10 60 10 60 50\n",
    "2\n1 10000\n",
    "3\n1 10000 1\n",
    "5\n10000 10000 10000 10000 10000\n",
    "200\n" + " ".join(str(1 if i % 2 == 0 else 10000) for i in range(200)) + "\n",
    "200\n" + " ".join(str((i * 7919) % 10000 + 1) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 5), st.integers(2, 200)))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        hs = draw(st.lists(st.integers(1, 10000), min_size=n, max_size=n))
    elif mode == 1:
        hs = draw(st.lists(st.integers(1, 10), min_size=n, max_size=n))
    elif mode == 2:
        hs = draw(st.lists(st.sampled_from([1, 10000]), min_size=n, max_size=n))
    else:
        v = draw(st.integers(1, 10000))
        hs = [v] * n
    return f"{n}\n{' '.join(map(str, hs))}\n"


def inputs():
    return _gen()
