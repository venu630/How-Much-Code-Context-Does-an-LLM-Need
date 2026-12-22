# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "oxo\n",
    "ooo\n",
    "xxx\n",
    "oxx\n",
    "xox\n",
    "xxo\n",
    "oox\n",
    "xoo\n",
]


def inputs():
    return st.text(alphabet="ox", min_size=3, max_size=3).map(lambda s: s + "\n")
