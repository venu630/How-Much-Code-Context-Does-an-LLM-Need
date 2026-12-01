# MASK_UNREACHABLE
from hypothesis import strategies as st

LIM = 10**9

EXAMPLES = [
    "1 2 1 1\n",
    "3 5 -4 -2\n",
    "-1000000000 0 -1000000000 0\n",
    "-1000000000 1000000000 -1000000000 1000000000\n",
    "1000000000 1000000000 -1000000000 -1000000000\n",
    "0 0 0 0\n",
    "-5 -3 2 7\n",
    "-1000000000 -1000000000 -1000000000 -1000000000\n",
    "-3 2 -7 5\n",
    "1000000000 1000000000 1000000000 1000000000\n",
]

_special = [-LIM, -LIM + 1, -2, -1, 0, 1, 2, LIM - 1, LIM]

_val = st.one_of(
    st.sampled_from(_special),
    st.integers(min_value=-10, max_value=10),
    st.integers(min_value=-LIM, max_value=LIM),
)


@st.composite
def _pair(draw):
    x = draw(_val)
    y = draw(_val)
    if x > y:
        x, y = y, x
    return x, y


@st.composite
def _input(draw):
    a, b = draw(_pair())
    c, d = draw(_pair())
    return f"{a} {b} {c} {d}\n"


def inputs():
    return _input()
