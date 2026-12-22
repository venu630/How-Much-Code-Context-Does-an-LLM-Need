# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 2\n2 1\n",
    "5 5\n2 3\n",
    "2 4\n2 4\n",
    "1 1\n1 1\n",
    "20 20\n1 1\n",
    "20 20\n20 20\n",
    "20 1\n10 1\n",
    "1 20\n1 7\n",
]


@st.composite
def _gen(draw):
    H = draw(st.integers(1, 20))
    W = draw(st.integers(1, 20))
    h = draw(st.integers(1, H))
    w = draw(st.integers(1, W))
    return f"{H} {W}\n{h} {w}\n"


def inputs():
    return _gen()
