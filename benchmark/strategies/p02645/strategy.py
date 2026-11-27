# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "takahashi\n",
    "naohiro\n",
    "abc\n",
    "aaa\n",
    "zzzzzzzzzzzzzzzzzzzz\n",
    "abcdefghijklmnopqrst\n",
    "xyzw\n",
]

def inputs():
    return st.text(alphabet=string.ascii_lowercase, min_size=3, max_size=20).map(lambda s: s + "\n")
