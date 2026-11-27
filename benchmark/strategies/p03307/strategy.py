# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n",
    "10\n",
    "999999999\n",
    "1\n",
    "2\n",
    "1000000000\n",
    "536870912\n",
    "7\n",
]


def inputs():
    small = st.integers(min_value=1, max_value=100)
    big = st.integers(min_value=1, max_value=10**9)
    edge = st.sampled_from([1, 2, 3, 10**9, 10**9 - 1, 2**29, 2**29 + 1])
    return st.one_of(small, big, edge).map(lambda n: f"{n}\n")
