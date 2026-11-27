# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXK = 50 * 10**16

EXAMPLES = [
    "0\n",
    "1\n",
    "2\n",
    "3\n",
    "1234567894848\n",
    "49\n",
    "50\n",
    "51\n",
    f"{MAXK}\n",
    f"{MAXK - 1}\n",
]


def inputs():
    small = st.integers(min_value=0, max_value=200)
    big = st.integers(min_value=0, max_value=MAXK)
    near_mult = st.builds(
        lambda d, m: min(MAXK, d * 50 + m),
        st.integers(min_value=0, max_value=MAXK // 50),
        st.integers(min_value=0, max_value=49),
    )
    edge = st.sampled_from([0, 1, 2, 49, 50, MAXK, MAXK - 1, MAXK - 49])
    return st.one_of(small, big, near_mult, edge).map(lambda k: f"{k}\n")
