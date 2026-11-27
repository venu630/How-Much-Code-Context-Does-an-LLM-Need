# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = ["6\n", "27\n", "1\n", "32\n", "16\n", "24\n", "2\n", "31\n"]


def inputs():
    return st.integers(min_value=1, max_value=32).map(lambda k: f"{k}\n")
