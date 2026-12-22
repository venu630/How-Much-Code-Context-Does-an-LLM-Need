# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 4\n",
    "2 2\n",
    "100 100\n",
    "2 100\n",
    "100 2\n",
    "50 51\n",
    "99 3\n",
]


def inputs():
    val = st.one_of(st.sampled_from([2, 3, 99, 100]), st.integers(min_value=2, max_value=100))
    return st.tuples(val, val).map(lambda t: f"{t[0]} {t[1]}\n")
