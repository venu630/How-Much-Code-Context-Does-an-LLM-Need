# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1\n",
    "3\n",
    "10\n",
    "100000\n",
    "2\n",
    "99999\n",
    "12\n",
    "50000\n",
]


def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=20),
        st.integers(min_value=1, max_value=100000),
        st.sampled_from([1, 2, 99999, 100000]),
    ).map(lambda n: f"{n}\n")
