import hypothesis.strategies as st

EXAMPLES = [
    "5 3\n10 30 40 50 20\n",
    "3 1\n10 20 10\n",
    "2 100\n10 10\n",
    "10 4\n40 10 20 70 80 10 20 70 80 60\n",
    "2 1\n1 10000\n",
    "200 100\n" + " ".join(str((i * 7919) % 10000 + 1) for i in range(200)) + "\n",
    "200 1\n" + " ".join(str(10000 if i % 2 else 1) for i in range(200)) + "\n",
    "50 7\n" + " ".join("5" for _ in range(50)) + "\n",
    "6 2\n1 10000 1 10000 1 10000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 10), st.integers(2, 200)))
    k = draw(st.one_of(st.integers(1, 5), st.integers(1, 100), st.just(100), st.just(1)))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        hs = draw(st.lists(st.integers(1, 10000), min_size=n, max_size=n))
    elif mode == 1:
        hs = draw(st.lists(st.integers(1, 5), min_size=n, max_size=n))
    else:
        hs = draw(st.lists(st.sampled_from([1, 10000, 5000]), min_size=n, max_size=n))
    return f"{n} {k}\n" + " ".join(map(str, hs)) + "\n"


def inputs():
    return _gen()
