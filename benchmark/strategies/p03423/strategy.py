# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "8\n",
    "2\n",
    "9\n",
    "1\n",
    "3\n",
    "1000\n",
    "999\n",
    "5\n",
    "4\n",
    "998\n",
]


def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=1000),
        st.sampled_from([1, 2, 3, 4, 5, 6, 7, 998, 999, 1000]),
    ).map(lambda n: f"{n}\n")
