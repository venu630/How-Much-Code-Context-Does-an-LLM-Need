# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "1\n",
    "2\n",
    "3\n",
    "4\n",
    "5\n",
]

def inputs():
    return st.integers(min_value=1, max_value=5).map(lambda k: f"{k}\n")
