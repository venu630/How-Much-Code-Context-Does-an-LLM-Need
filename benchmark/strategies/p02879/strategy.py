# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 5\n",
    "5 10\n",
    "9 9\n",
    "1 1\n",
    "20 20\n",
    "9 10\n",
    "10 9\n",
    "1 20\n",
]


@st.composite
def _gen(draw):
    a = draw(st.one_of(st.integers(1, 9), st.integers(1, 20), st.sampled_from([1, 9, 10, 20])))
    b = draw(st.one_of(st.integers(1, 9), st.integers(1, 20), st.sampled_from([1, 9, 10, 20])))
    return f"{a} {b}\n"


def inputs():
    return _gen()
