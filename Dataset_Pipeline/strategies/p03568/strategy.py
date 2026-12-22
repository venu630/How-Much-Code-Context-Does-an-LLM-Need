# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2\n2 3\n",
    "3\n3 3 3\n",
    "1\n100\n",
    "10\n90 52 56 71 44 8 13 30 57 84\n",
    "1\n1\n",
    "10\n1 1 1 1 1 1 1 1 1 1\n",
    "10\n100 100 100 100 100 100 100 100 100 100\n",
    "5\n1 2 99 100 50\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=10))
    a = draw(st.lists(st.integers(min_value=1, max_value=100), min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()
