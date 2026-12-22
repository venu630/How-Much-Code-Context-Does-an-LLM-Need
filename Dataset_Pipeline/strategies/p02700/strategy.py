# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "10 9 10 10\n",
    "46 4 40 5\n",
    "1 1 1 1\n",
    "100 100 100 100\n",
    "1 1 100 100\n",
    "100 1 100 1\n",
    "1 100 100 1\n",
    "100 1 1 100\n",
]

def inputs():
    v = st.integers(min_value=1, max_value=100)
    return st.tuples(v, v, v, v).map(lambda t: " ".join(map(str, t)) + "\n")
