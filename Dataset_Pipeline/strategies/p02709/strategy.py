from hypothesis import strategies as st

EXAMPLES = [
    "4\n1 3 4 2\n",
    "6\n5 5 6 1 1 1\n",
    "6\n8 6 9 1 2 1\n",
    "2\n1 1\n",
    "2\n1000000000 1\n",
    "3\n1000000000 1000000000 1000000000\n",
    "200\n" + " ".join(str(1000000000 - i) for i in range(200)) + "\n",
    "150\n" + " ".join(str(i + 1) for i in range(150)) + "\n",
    "100\n" + " ".join(str((i * 7919) % 1000 + 1) for i in range(100)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 6), st.integers(2, 40), st.integers(2, 200)))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        vals = draw(st.lists(st.integers(1, 5), min_size=n, max_size=n))
    elif mode == 1:
        vals = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    elif mode == 2:
        v = draw(st.integers(1, 10**9))
        vals = [v] * n
    else:
        vals = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
        vals.sort(reverse=draw(st.booleans()))
    return f"{n}\n{' '.join(map(str, vals))}\n"


def inputs():
    return _gen()
