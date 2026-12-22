# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 2\n",
    "3 2\n",
    "10 10\n",
    "100000 50000\n",
    "2 1\n",
    "200000 1\n",
    "5 1000\n",
    "1000 1000\n",
    "7 3\n",
]


def inputs():
    @st.composite
    def gen(draw):
        n = draw(st.one_of(st.integers(2, 10), st.integers(2, 3000)))
        m = draw(st.one_of(st.integers(1, 10), st.integers(1, 3000)))
        return f"{n} {m}\n"
    return gen()
