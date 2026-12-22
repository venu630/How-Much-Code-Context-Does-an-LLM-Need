# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "10 3 5\n",
    "10 7 5\n",
    "100 100 100\n",
    "1 0 0\n",
    "1 1 1\n",
    "1 1 0\n",
    "100 0 100\n",
    "100 50 51\n",
    "100 50 50\n",
    "7 7 0\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.sampled_from([1, 2, 50, 99, 100]), st.integers(1, 100)))
    a = draw(st.one_of(st.sampled_from([0, n]), st.integers(0, n)))
    b = draw(st.one_of(st.sampled_from([0, n, n - a]), st.integers(0, n)))
    return f"{n} {a} {b}\n"


def inputs():
    return _gen()
