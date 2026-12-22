# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = ["20\n", "60\n", "1\n", "100\n", "15\n", "14\n", "16\n", "30\n", "45\n", "90\n"]

def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=100),
        st.sampled_from([1, 14, 15, 16, 29, 30, 31, 89, 90, 91, 99, 100]),
    ).map(lambda n: f"{n}\n")
