# MASK_UNREACHABLE
import string
from hypothesis import strategies as st

EXAMPLES = [
    "B\n",
    "a\n",
    "A\n",
    "Z\n",
    "z\n",
    "m\n",
    "Q\n",
]


def inputs():
    return st.sampled_from(list(string.ascii_letters)).map(lambda c: c + "\n")
