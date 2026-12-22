# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "999\n",
    "1000\n",
    "1481\n",
    "1\n",
    "1998\n",
    "998\n",
    "1001\n",
    "500\n",
]


def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=1998),
        st.sampled_from([1, 2, 998, 999, 1000, 1001, 1997, 1998]),
    ).map(lambda n: f"{n}\n")
