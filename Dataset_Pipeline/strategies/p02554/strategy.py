# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2\n",
    "1\n",
    "869121\n",
    "1000000\n",
    "3\n",
    "999999\n",
    "10\n",
]

def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=10**6),
        st.sampled_from([1, 2, 3, 10**6, 10**6 - 1]),
    ).map(lambda n: f"{n}\n")
