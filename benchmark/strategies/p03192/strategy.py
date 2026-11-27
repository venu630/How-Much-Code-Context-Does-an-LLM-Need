# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1222\n",
    "3456\n",
    "9592\n",
    "1000\n",
    "9999\n",
    "2222\n",
    "2000\n",
    "1002\n",
]


def inputs():
    return st.one_of(
        st.integers(min_value=1000, max_value=9999),
        st.sampled_from([1000, 9999, 2222, 2000, 1222, 2221, 1002, 2002, 1020, 1200, 9992]),
    ).map(lambda n: f"{n}\n")
