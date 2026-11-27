# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "1\n",
    "0\n",
    "0\n",
    "1\n",
    "1\n",
]


def inputs():
    return st.sampled_from([0, 1]).map(lambda x: f"{x}\n")
