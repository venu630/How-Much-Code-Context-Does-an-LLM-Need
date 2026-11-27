# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "117\n",
    "123\n",
    "777\n",
    "100\n",
    "999\n",
    "700\n",
    "170\n",
    "107\n",
    "888\n",
]


def inputs():
    return st.integers(min_value=100, max_value=999).map(lambda n: f"{n}\n")
