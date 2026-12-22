# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1 6 3\n",
    "11 5 5\n",
    "100 100 100\n",
    "1 1 1\n",
    "1 100 50\n",
    "100 1 100\n",
    "1 2 3\n",
    "99 1 100\n",
]


def inputs():
    v = st.integers(min_value=1, max_value=100)
    return st.tuples(v, v, v).map(lambda t: "%d %d %d\n" % t)
