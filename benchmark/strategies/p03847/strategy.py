# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n",
    "1\n",
    "2\n",
    "1422\n",
    "1000000000000000000\n",
    "576460752303423488\n",
    "576460752303423487\n",
    "999999999999999999\n",
    "7\n",
    "123456789012345678\n",
]


def inputs():
    small = st.integers(min_value=1, max_value=100)
    big = st.integers(min_value=1, max_value=10**18)
    pow2 = st.integers(min_value=0, max_value=59).map(lambda k: 1 << k)
    pow2m1 = st.integers(min_value=1, max_value=59).map(lambda k: (1 << k) - 1)
    return st.one_of(small, big, pow2, pow2m1).map(lambda n: f"{n}\n")
