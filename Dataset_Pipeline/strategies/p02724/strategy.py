# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1024\n",
    "0\n",
    "1000000000\n",
    "1\n",
    "4\n",
    "5\n",
    "499\n",
    "500\n",
    "504\n",
    "999999999\n",
]


def inputs():
    small = st.integers(min_value=0, max_value=1000)
    big = st.integers(min_value=0, max_value=10**9)
    near = st.builds(
        lambda k, r: min(10**9, k * 500 + r),
        st.integers(min_value=0, max_value=2 * 10**6),
        st.sampled_from([0, 1, 4, 5, 9, 10, 495, 499]),
    )
    edge = st.sampled_from([0, 1, 4, 5, 499, 500, 10**9, 10**9 - 1])
    return st.one_of(small, big, near, edge).map(lambda x: f"{x}\n")
