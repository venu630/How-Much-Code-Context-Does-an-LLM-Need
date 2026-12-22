# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1199\n",
    "1200\n",
    "4208\n",
    "0\n",
    "2799\n",
    "2800\n",
    "1\n",
    "2000\n",
]


def inputs():
    boundary = st.sampled_from([0, 1, 1198, 1199, 1200, 1201, 2799, 2800, 2801, 4207, 4208])
    anyval = st.integers(min_value=0, max_value=4208)
    return st.one_of(boundary, anyval).map(lambda r: f"{r}\n")
