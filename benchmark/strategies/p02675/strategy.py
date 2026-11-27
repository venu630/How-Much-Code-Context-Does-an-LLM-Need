# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "16\n",
    "2\n",
    "183\n",
    "1\n",
    "999\n",
    "10\n",
    "3\n",
    "100\n",
    "993\n",
    "8\n",
]


def inputs():
    return st.integers(min_value=1, max_value=999).map(lambda n: f"{n}\n")
