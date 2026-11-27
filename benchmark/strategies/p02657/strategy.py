# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 5\n",
    "100 100\n",
    "1 1\n",
    "1 100\n",
    "100 1\n",
    "37 59\n",
    "50 50\n",
]


def inputs():
    v = st.one_of(st.sampled_from([1, 2, 99, 100]), st.integers(min_value=1, max_value=100))
    return st.tuples(v, v).map(lambda t: f"{t[0]} {t[1]}\n")
