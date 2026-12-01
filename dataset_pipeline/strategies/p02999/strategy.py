# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "0 0\n",
    "0 9\n",
    "9 0\n",
    "0 5\n",
    "4 0\n",
    "0 1\n",
    "1 0\n",
]


@st.composite
def _gen(draw):
    v = draw(st.integers(min_value=0, max_value=9))
    zero_first = draw(st.booleans())
    if zero_first:
        x, a = 0, v
    else:
        x, a = v, 0
    return f"{x} {a}\n"


def inputs():
    return _gen()
