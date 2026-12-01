# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 5\n",
    "1 1\n",
    "100 100\n",
    "3 1\n",
    "1 3\n",
    "1 2\n",
    "100 1\n",
    "99 99\n",
    "2 2\n",
    "97 98\n",
]


def inputs():
    return st.tuples(
        st.integers(min_value=1, max_value=100),
        st.integers(min_value=1, max_value=100),
    ).map(lambda t: f"{t[0]} {t[1]}\n")
