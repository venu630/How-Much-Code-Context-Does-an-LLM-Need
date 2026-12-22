# MASK_UNREACHABLE
import string
from hypothesis import strategies as st

EXAMPLES = [
    "a\n",
    "z\n",
    "s\n",
    "e\n",
    "i\n",
    "o\n",
    "u\n",
    "b\n",
    "y\n",
]


def inputs():
    return st.sampled_from(list(string.ascii_lowercase)).map(lambda c: c + "\n")
