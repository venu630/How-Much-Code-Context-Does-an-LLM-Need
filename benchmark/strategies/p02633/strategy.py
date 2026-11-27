# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "90\n",
    "1\n",
    "179\n",
    "120\n",
    "7\n",
    "45\n",
    "72\n",
    "100\n",
]


def inputs():
    return st.integers(min_value=1, max_value=179).map(lambda x: f"{x}\n")
