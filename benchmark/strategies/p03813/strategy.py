# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1000\n",
    "2000\n",
    "1\n",
    "3000\n",
    "1199\n",
    "1200\n",
    "1201\n",
]


def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=3000),
        st.sampled_from([1, 2, 1198, 1199, 1200, 1201, 2999, 3000]),
    ).map(lambda x: f"{x}\n")
