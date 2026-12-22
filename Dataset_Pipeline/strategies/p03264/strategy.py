# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n",
    "2\n",
    "100\n",
    "6\n",
    "11\n",
    "50\n",
    "99\n",
    "4\n",
]


def inputs():
    return st.integers(min_value=2, max_value=100).map(lambda k: f"{k}\n")
