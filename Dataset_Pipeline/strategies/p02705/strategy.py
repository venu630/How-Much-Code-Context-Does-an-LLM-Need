# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = ["1\n", "73\n", "100\n", "2\n", "99\n", "50\n", "37\n"]


def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=100),
        st.sampled_from([1, 2, 100, 99]),
    ).map(lambda r: f"{r}\n")
