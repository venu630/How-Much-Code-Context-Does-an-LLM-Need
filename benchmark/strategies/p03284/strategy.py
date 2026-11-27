# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "7 3\n",
    "100 10\n",
    "1 1\n",
    "1 100\n",
    "100 1\n",
    "100 100\n",
    "99 100\n",
    "97 7\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=100))
    k = draw(st.integers(min_value=1, max_value=100))
    return f"{n} {k}\n"


def inputs():
    return _gen()
