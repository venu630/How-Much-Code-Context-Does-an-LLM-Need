# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "6\n",
    "2\n",
    "3\n",
    "4\n",
    "5\n",
    "7\n",
    "1000\n",
    "999\n",
]


def inputs():
    return st.one_of(
        st.integers(min_value=2, max_value=12),
        st.integers(min_value=2, max_value=1000),
    ).map(lambda n: f"{n}\n")
