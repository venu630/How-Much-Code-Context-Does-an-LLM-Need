# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "7\n",
    "32\n",
    "1\n",
    "100\n",
    "2\n",
    "3\n",
    "63\n",
    "64\n",
    "65\n",
]

def inputs():
    return st.integers(min_value=1, max_value=100).map(lambda n: f"{n}\n")
