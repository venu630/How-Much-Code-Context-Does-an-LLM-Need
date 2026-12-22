from hypothesis import strategies as st

EXAMPLES = [
    "1 2\n",
    "0 0\n",
    "1 0\n",
    "1 1\n",
    "2 1\n",
    "2 3\n",
    "3 5\n",
    "5 31\n",
    "10 1000000000\n",
    "8 255\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 9))
    if mode <= 5:
        M = draw(st.integers(2, 10))
        K = draw(st.integers(1, 2 ** M - 1))
    elif mode == 6:
        M = draw(st.integers(0, 10))
        K = 0
    elif mode == 7:
        M = draw(st.integers(0, 1))
        K = draw(st.integers(0, 3))
    elif mode == 8:
        M = draw(st.integers(0, 10))
        K = draw(st.sampled_from([2 ** M, 2 ** (M + 1), 10 ** 9]))
    else:
        M = draw(st.integers(0, 10))
        K = draw(st.integers(0, 10 ** 9))
    return f"{M} {K}\n"


def inputs():
    return _gen()
