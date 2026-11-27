# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5 7 5\n",
    "1 1 7\n",
    "-100 100 100\n",
    "100 -100 -100\n",
    "0 0 -1\n",
    "-100 -100 100\n",
    "3 -3 -3\n",
    "100 99 100\n",
]


@st.composite
def _gen(draw):
    x = draw(st.integers(-100, 100))
    y = draw(st.integers(-100, 100).filter(lambda v: v != x))
    pos = draw(st.integers(0, 2))
    vals = [x, x, x]
    vals[pos] = y
    return " ".join(map(str, vals)) + "\n"


def inputs():
    return _gen()
