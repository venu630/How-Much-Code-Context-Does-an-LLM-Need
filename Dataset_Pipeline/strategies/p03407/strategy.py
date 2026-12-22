# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "50 100 120\n",
    "500 100 1000\n",
    "19 123 143\n",
    "19 123 142\n",
    "1 1 1\n",
    "1 1 1000\n",
    "500 500 1000\n",
    "500 500 999\n",
    "1 1 2\n",
    "1 1 3\n",
]


@st.composite
def _gen(draw):
    a = draw(st.integers(1, 500))
    b = draw(st.integers(1, 500))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        c = draw(st.integers(1, 1000))
    else:
        c = a + b + (mode - 2)
        c = max(1, min(1000, c))
    return f"{a} {b} {c}\n"


def inputs():
    return _gen()
