# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n",
    "0\n",
    "1\n",
    "2\n",
    "44\n",
    "43\n",
    "20\n",
]


def inputs():
    return st.one_of(
        st.sampled_from([0, 1, 2, 44]),
        st.integers(min_value=0, max_value=44),
    ).map(lambda n: f"{n}\n")
