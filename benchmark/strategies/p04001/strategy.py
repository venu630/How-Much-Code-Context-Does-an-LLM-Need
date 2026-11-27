# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "125\n",
    "9999999999\n",
    "1\n",
    "9\n",
    "11\n",
    "1111111111\n",
    "123456789\n",
    "987654321\n",
    "5\n",
    "1919191919\n",
]


def inputs():
    return st.text(alphabet="123456789", min_size=1, max_size=10).map(lambda s: s + "\n")
