# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "+-++\n",
    "-+--\n",
    "----\n",
    "++++\n",
    "+-+-\n",
    "--++\n",
]


def inputs():
    return st.text(alphabet="+-", min_size=4, max_size=4).map(lambda s: s + "\n")
