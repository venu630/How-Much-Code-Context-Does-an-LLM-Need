# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2\n",
    "100\n",
    "1\n",
    "3\n",
    "50\n",
    "99\n",
    "7\n",
]


def inputs():
    return st.integers(min_value=1, max_value=100).map(lambda r: f"{r}\n")
