# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 10\n",
    "8 9\n",
    "8 8\n",
    "2 20\n",
    "20 20\n",
    "2 1\n",
    "2 2\n",
    "20 2\n",
    "3 20\n",
]

@st.composite
def _gen(draw):
    a = draw(st.integers(min_value=2, max_value=20))
    if draw(st.integers(min_value=0, max_value=9)) == 0:
        b = 1
    else:
        b = draw(st.integers(min_value=2, max_value=20))
    return f"{a} {b}\n"

def inputs():
    return _gen()
