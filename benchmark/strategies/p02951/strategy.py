# MASK_UNREACHABLE
# Note: the reference program evaluates `len(S)` before the local `S` is assigned.
# It therefore raises UnboundLocalError on every input, so lines 30-39 can never run.
# The generator below still produces correct inputs for the stated problem
# (one line "A B C" with 1 <= B <= A <= 20 and 1 <= C <= 20).
from hypothesis import strategies as st

EXAMPLES = [
    "6 4 3\n",
    "8 3 9\n",
    "12 3 7\n",
    "1 1 1\n",
    "20 20 20\n",
    "20 1 20\n",
    "20 1 1\n",
    "5 5 1\n",
    "10 3 7\n",
]


@st.composite
def _gen(draw):
    a = draw(st.integers(min_value=1, max_value=20))
    b = draw(st.integers(min_value=1, max_value=a))
    c = draw(st.integers(min_value=1, max_value=20))
    return f"{a} {b} {c}\n"


def inputs():
    return _gen()
