# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 2\n",
    "5 5\n",
    "31 10\n",
    "10 90\n",
    "1 1\n",
    "100 100\n",
    "100 50\n",
    "100 51\n",
    "99 50\n",
    "1 100\n",
]


@st.composite
def _boundary(draw):
    n = draw(st.integers(1, 100))
    m = (n + 1) // 2
    k = draw(st.sampled_from([m - 1, m, m + 1]))
    k = max(1, min(100, k))
    return f"{n} {k}\n"


@st.composite
def _random(draw):
    n = draw(st.integers(1, 100))
    k = draw(st.integers(1, 100))
    return f"{n} {k}\n"


def inputs():
    return st.one_of(_boundary(), _random())
