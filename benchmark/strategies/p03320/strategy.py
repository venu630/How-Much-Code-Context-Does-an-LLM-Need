# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "10\n",
    "1\n",
    "9\n",
    "18\n",
    "27\n",
    "28\n",
    "100\n",
    "300\n",
    "639\n",
]


def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=30),
        st.integers(min_value=1, max_value=639),
        st.sampled_from([1, 9, 10, 27, 45, 639, 638]),
    ).map(lambda k: f"{k}\n")
