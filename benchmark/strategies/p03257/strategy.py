# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2\n",
    "3\n",
    "4\n",
    "5\n",
    "6\n",
    "7\n",
]


def inputs():
    return st.integers(min_value=2, max_value=7).map(lambda n: f"{n}\n")
