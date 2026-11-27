# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "ant\nobe\nrec\n",
    "edu\ncat\nion\n",
    "aaa\naaa\naaa\n",
    "zzz\nzzz\nzzz\n",
    "abc\ndef\nghi\n",
    "zyx\nwvu\ntsr\n",
    "azz\nzaz\nzza\n",
]


def inputs():
    row = st.text(alphabet=string.ascii_lowercase, min_size=3, max_size=3)
    return st.tuples(row, row, row).map(lambda t: "\n".join(t) + "\n")
