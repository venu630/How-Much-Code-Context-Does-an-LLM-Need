# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "ABC\n",
    "ARC\n",
    "ABC\n",
    "ARC\n",
    "ABC\n",
]


def inputs():
    return st.sampled_from(["ABC", "ARC"]).map(lambda s: s + "\n")
