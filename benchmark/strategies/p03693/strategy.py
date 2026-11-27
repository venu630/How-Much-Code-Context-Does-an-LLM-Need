# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 3 2\n",
    "2 3 4\n",
    "1 1 1\n",
    "9 9 9\n",
    "1 1 2\n",
    "5 2 8\n",
    "7 1 6\n",
    "3 6 4\n",
    "9 8 8\n",
]


def inputs():
    d = st.integers(min_value=1, max_value=9)
    return st.tuples(d, d, d).map(lambda t: "%d %d %d\n" % t)
