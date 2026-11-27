# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "ABA\n",
    "BBA\n",
    "BBB\n",
    "AAA\n",
    "AAB\n",
    "BAA\n",
    "ABB\n",
    "BAB\n",
]


def inputs():
    return st.text(alphabet="AB", min_size=3, max_size=3).map(lambda s: s + "\n")
