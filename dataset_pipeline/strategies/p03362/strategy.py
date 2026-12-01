# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5\n",
    "6\n",
    "8\n",
    "55\n",
    "54\n",
    "30\n",
    "7\n",
]


def inputs():
    return st.integers(min_value=5, max_value=55).map(lambda n: f"{n}\n")
