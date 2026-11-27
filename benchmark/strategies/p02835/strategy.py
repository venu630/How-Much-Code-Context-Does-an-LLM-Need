# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5 7 9\n",
    "13 7 2\n",
    "1 1 1\n",
    "13 13 13\n",
    "7 7 7\n",
    "8 7 7\n",
    "1 7 13\n",
    "10 11 1\n",
]


@st.composite
def _boundary(draw):
    target = draw(st.sampled_from([21, 22]))
    a = draw(st.integers(1, 13))
    lo = max(1, target - a - 13)
    hi = min(13, target - a - 1)
    if lo > hi:
        a = 8
        lo = max(1, target - a - 13)
        hi = min(13, target - a - 1)
    b = draw(st.integers(lo, hi))
    c = target - a - b
    return f"{a} {b} {c}\n"


@st.composite
def _any(draw):
    a = draw(st.integers(1, 13))
    b = draw(st.integers(1, 13))
    c = draw(st.integers(1, 13))
    return f"{a} {b} {c}\n"


def inputs():
    return st.one_of(_any(), _boundary())
