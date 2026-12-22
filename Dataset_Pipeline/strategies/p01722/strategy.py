# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "0\n",
    "1\n",
    "2\n",
    "3\n",
    "4\n",
    "100\n",
    "1000000000\n",
    "123456789012345678901234567890\n",
]


def inputs():
    small = st.integers(min_value=0, max_value=5)
    mid = st.integers(min_value=0, max_value=10**6)
    big = st.integers(min_value=0, max_value=10**30)
    return st.one_of(small, small, mid, big).map(lambda n: f"{n}\n")
