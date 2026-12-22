# MASK_UNREACHABLE
import hypothesis.strategies as st


def _make(k):
    vals = [0 if i == k else i for i in range(1, 6)]
    return " ".join(map(str, vals)) + "\n"


EXAMPLES = [
    "0 2 3 4 5\n",
    "1 0 3 4 5\n",
    "1 2 0 4 5\n",
    "1 2 3 0 5\n",
    "1 2 3 4 0\n",
]


def inputs():
    return st.integers(min_value=1, max_value=5).map(_make)
