# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 10 20\n",
    "4 40 60\n",
    "2 1 2\n",
    "5 100 200\n",
    "2 100 101\n",
    "5 1 200\n",
    "3 50 51\n",
    "2 199 200\n" if False else "2 99 100\n",
]


@st.composite
def _gen(draw):
    r = draw(st.integers(min_value=2, max_value=5))
    d = draw(st.integers(min_value=1, max_value=100))
    x = draw(st.integers(min_value=d + 1, max_value=200))
    return f"{r} {d} {x}\n"


def inputs():
    return _gen()
