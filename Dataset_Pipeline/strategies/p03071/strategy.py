# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5 3\n",
    "3 4\n",
    "6 6\n",
    "3 3\n",
    "20 20\n",
    "3 20\n",
    "20 3\n",
    "19 20\n",
]


@st.composite
def _gen(draw):
    a = draw(st.integers(min_value=3, max_value=20))
    if draw(st.integers(0, 2)) == 0:
        b = a
    else:
        b = draw(st.integers(min_value=3, max_value=20))
    return f"{a} {b}\n"


def inputs():
    return _gen()
