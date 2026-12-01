# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "25\n",
    "30\n",
    "29\n",
    "-40\n",
    "40\n",
    "0\n",
    "31\n",
    "-1\n",
]


def inputs():
    return st.one_of(
        st.integers(min_value=-40, max_value=40),
        st.sampled_from([-40, 29, 30, 31, 40, 0]),
    ).map(lambda x: f"{x}\n")
