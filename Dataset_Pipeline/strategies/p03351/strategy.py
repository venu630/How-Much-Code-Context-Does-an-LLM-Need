# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 7 9 3\n",
    "100 10 1 2\n",
    "10 10 10 1\n",
    "1 100 2 10\n",
    "1 1 1 1\n",
    "100 100 100 100\n",
    "1 100 100 99\n",
    "1 50 100 49\n",
    "1 50 100 50\n",
]


@st.composite
def _boundary(draw):
    d = draw(st.integers(1, 100))
    a = draw(st.integers(1, 100))
    offs = st.sampled_from([0, d, -d, d + 1, -(d + 1), 1, -1])
    b = a + draw(offs)
    b = min(100, max(1, b))
    c = b + draw(offs)
    c = min(100, max(1, c))
    return f"{a} {b} {c} {d}\n"


@st.composite
def _random(draw):
    a = draw(st.integers(1, 100))
    b = draw(st.integers(1, 100))
    c = draw(st.integers(1, 100))
    d = draw(st.integers(1, 100))
    return f"{a} {b} {c} {d}\n"


def inputs():
    return st.one_of(_boundary(), _random())
