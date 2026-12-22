# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "8\n",
    "7\n",
    "54\n",
    "1\n",
    "2\n",
    "4\n",
    "100\n",
    "27\n",
    "97\n",
    "3\n",
]


def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=100),
        st.sampled_from([1, 2, 3, 4, 27, 97, 100]),
    ).map(lambda s: f"{s}\n")
