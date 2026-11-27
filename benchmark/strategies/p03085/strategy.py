# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "A\n",
    "C\n",
    "G\n",
    "T\n",
]


def inputs():
    return st.sampled_from(["A", "C", "G", "T"]).map(lambda c: c + "\n")
