# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4\n",
    "7\n",
    "1\n",
    "2\n",
    "3\n",
    "10\n",
    "1000\n",
    "5050\n",
    "10000000\n",
]


def inputs():
    small = st.integers(min_value=1, max_value=1000)
    tri = st.integers(min_value=1, max_value=4000).map(lambda k: k * (k + 1) // 2)
    big = st.integers(min_value=1, max_value=10**7)
    return st.one_of(small, small, tri, big).map(lambda n: f"{n}\n")
