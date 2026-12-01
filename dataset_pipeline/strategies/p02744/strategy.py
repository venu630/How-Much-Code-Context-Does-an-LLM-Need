# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1\n",
    "2\n",
    "3\n",
    "5\n",
    "9\n",
    "10\n",
]


def inputs():
    return st.integers(min_value=1, max_value=10).map(lambda n: f"{n}\n")
