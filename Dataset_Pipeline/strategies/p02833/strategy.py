# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "12\n",
    "5\n",
    "1000000000000000000\n",
    "0\n",
    "1\n",
    "2\n",
    "10\n",
    "999999999999999999\n",
    "50\n",
    "100\n",
]


def inputs():
    small = st.integers(min_value=0, max_value=200)
    big = st.integers(min_value=0, max_value=10**18)
    even_big = st.integers(min_value=0, max_value=5 * 10**17).map(lambda x: 2 * x)
    pow5 = st.integers(min_value=1, max_value=25).flatmap(
        lambda k: st.integers(min_value=-2, max_value=2).map(
            lambda d: min(max(2 * 5**k + d, 0), 10**18)
        )
    )
    return st.one_of(small, big, even_big, pow5).map(lambda n: f"{n}\n")
