# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n",
    "4\n",
    "5\n",
    "6\n",
    "99\n",
    "100\n",
    "50\n",
    "7\n",
]


def inputs():
    return st.one_of(
        st.sampled_from([3, 4, 5, 6, 99, 100]),
        st.integers(min_value=3, max_value=100),
    ).map(lambda n: f"{n}\n")
