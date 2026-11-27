# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5\n",
    "6\n",
    "1\n",
    "3\n",
    "7\n",
    "9\n",
    "2\n",
    "4\n",
]


def inputs():
    return st.integers(min_value=1, max_value=9).map(lambda x: f"{x}\n")
