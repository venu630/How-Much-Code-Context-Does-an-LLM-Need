# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4\n",
    "5\n",
    "2\n",
    "3\n",
    "1000000\n",
    "524288\n",
    "524287\n",
    "999999\n",
    "7\n",
]


def inputs():
    pow2 = st.integers(min_value=1, max_value=19).map(lambda k: 2 ** k)
    pow2m1 = st.integers(min_value=2, max_value=19).map(lambda k: 2 ** k - 1)
    pow2p1 = st.integers(min_value=1, max_value=19).map(lambda k: 2 ** k + 1)
    small = st.integers(min_value=2, max_value=50)
    general = st.integers(min_value=2, max_value=10 ** 6)
    edge = st.sampled_from([2, 3, 10 ** 6, 10 ** 6 - 1])
    return st.one_of(pow2, pow2m1, pow2p1, small, general, edge).map(lambda x: f"{x}\n")
