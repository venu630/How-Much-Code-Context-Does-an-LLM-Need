import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "3 1 3 1 2\n",
    "7 2 3 1 3\n",
    "10 3 4 2 5\n",
    "1 1 1 1 1\n",
    "500 1 500 1 500\n",
    "300 2 50 1 10\n",
    "10 5 10 3 4\n",
    "200 1 1 200 200\n",
    "12 1 12 2 3\n",
]


@st.composite
def _gen(draw):
    small = draw(st.booleans())
    if small:
        N = draw(st.integers(1, 15))
    else:
        N = draw(st.integers(1, 300))
    A = draw(st.integers(1, N))
    B = draw(st.integers(A, N))
    reach = draw(st.integers(0, 9)) < 8
    if reach:
        cmax = max(1, N // A)
        C = draw(st.integers(1, cmax))
    else:
        C = draw(st.integers(1, N))
    D = draw(st.integers(C, N))
    return f"{N} {A} {B} {C} {D}\n"


def inputs():
    return _gen()
