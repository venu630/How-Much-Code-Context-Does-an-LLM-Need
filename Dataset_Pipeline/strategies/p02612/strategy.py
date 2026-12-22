# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1900\n",
    "3000\n",
    "1\n",
    "10000\n",
    "999\n",
    "1000\n",
    "1001\n",
    "9999\n",
]


def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=10000),
        st.integers(min_value=1, max_value=10).map(lambda k: k * 1000),
        st.sampled_from([1, 999, 1000, 1001, 9999, 10000]),
    ).map(lambda n: f"{n}\n")
