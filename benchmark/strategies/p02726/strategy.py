from hypothesis import strategies as st

EXAMPLES = [
    "5 2 4\n",
    "3 1 3\n",
    "7 3 7\n",
    "10 4 8\n",
    "200 1 200\n",
    "200 1 3\n",
    "200 198 200\n",
    "4 1 3\n",
    "4 2 4\n",
    "150 50 120\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(3, 10), st.integers(3, 200)))
    x = draw(st.integers(1, n - 2))
    y = draw(st.integers(x + 2, n))
    return f"{n} {x} {y}\n"


def inputs():
    return _gen()
