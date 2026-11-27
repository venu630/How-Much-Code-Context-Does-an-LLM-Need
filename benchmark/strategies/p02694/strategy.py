# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "103\n",
    "1000000000000000000\n",
    "1333333333\n",
    "101\n",
    "102\n",
    "999999999999999999\n",
    "1000000\n",
    "12345678901234\n",
]


def inputs():
    small = st.integers(min_value=101, max_value=1000)
    mid = st.integers(min_value=101, max_value=10**9)
    big = st.integers(min_value=101, max_value=10**18)
    edge = st.sampled_from([101, 102, 103, 10**18, 10**18 - 1, 10**9, 10**12])
    return st.one_of(small, mid, big, edge).map(lambda x: f"{x}\n")
