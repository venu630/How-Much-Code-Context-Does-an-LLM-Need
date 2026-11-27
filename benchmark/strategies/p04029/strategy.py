# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n",
    "10\n",
    "1\n",
    "100\n",
    "2\n",
    "99\n",
]


def inputs():
    return st.one_of(
        st.sampled_from([1, 2, 100, 99]),
        st.integers(min_value=1, max_value=100),
    ).map(lambda n: f"{n}\n")
