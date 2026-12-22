# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1 3\n",
    "2 4\n",
    "1 2\n",
    "11 12\n",
    "1 12\n",
    "4 6\n",
    "9 11\n",
    "2 12\n",
    "8 10\n",
    "3 10\n",
]


@st.composite
def _pair(draw):
    x = draw(st.integers(min_value=1, max_value=11))
    y = draw(st.integers(min_value=x + 1, max_value=12))
    return f"{x} {y}\n"


def inputs():
    return _pair()
