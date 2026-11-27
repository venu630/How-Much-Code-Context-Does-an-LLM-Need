# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 2\n",
    "13 3\n",
    "1 1\n",
    "50 1\n",
    "50 50\n",
    "50 25\n",
    "2 1\n",
    "7 7\n",
]

@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=50))
    k = draw(st.integers(min_value=1, max_value=n))
    return f"{n} {k}\n"

def inputs():
    return _gen()
