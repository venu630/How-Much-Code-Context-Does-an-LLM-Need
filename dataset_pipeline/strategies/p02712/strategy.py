# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "15\n",
    "1\n",
    "1000000\n",
    "7\n",
    "3\n",
    "5\n",
    "777777\n",
    "999999\n",
    "70\n",
    "2\n",
]


def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=10**6),
        st.sampled_from([1, 2, 3, 5, 7, 15, 30, 77, 999999, 10**6]),
    ).map(lambda n: f"{n}\n")
