# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 2\n",
    "2 3\n",
    "1 1\n",
    "1 2\n",
    "1 500\n",
    "100 100\n",
    "3 5\n",
    "141421 356237\n",
    "5000 20000\n",
]


@st.composite
def _gen(draw):
    M = draw(st.one_of(st.integers(1, 10), st.integers(1, 20000)))
    N = draw(st.one_of(st.just(M), st.just(1), st.integers(1, M)))
    return f"{N} {M}\n"


def inputs():
    return _gen()
