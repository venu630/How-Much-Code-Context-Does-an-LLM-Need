# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 2\n",
    "5 7\n",
    "100 100\n",
    "2 100\n",
    "100 2\n",
    "3 3\n",
    "50 51\n",
]


def inputs():
    v = st.one_of(st.integers(min_value=2, max_value=100), st.sampled_from([2, 3, 99, 100]))
    return st.tuples(v, v).map(lambda t: f"{t[0]} {t[1]}\n")
