# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "100\n",
    "425\n",
    "999\n",
    "101\n",
    "998\n",
    "500\n",
    "680\n",
]


def inputs():
    return st.one_of(
        st.sampled_from([100, 101, 998, 999]),
        st.integers(min_value=100, max_value=999),
    ).map(lambda n: f"{n}\n")
