# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "internationalization\n",
    "smiles\n",
    "xyz\n",
    "aaa\n",
    "z" * 100 + "\n",
    "abcdefghijklmnopqrstuvwxyz\n",
    "abcd\n",
    ("qwertyuiop" * 10)[:99] + "\n",
]


def inputs():
    return st.text(alphabet=string.ascii_lowercase, min_size=3, max_size=100).map(lambda s: s + "\n")
