# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5 2 4\n",
    "2 1 2\n",
    "58 23 42\n",
    "100 1 100\n",
    "100 1 2\n",
    "100 99 100\n",
    "3 1 3\n",
    "3 1 2\n",
    "100 50 52\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.just(2), st.just(100), st.integers(2, 100)))
    a = draw(st.one_of(st.just(1), st.integers(1, n - 1)))
    b = draw(st.one_of(st.just(n), st.just(a + 1), st.integers(a + 1, n)))
    return f"{n} {a} {b}\n"


def inputs():
    return _gen()
