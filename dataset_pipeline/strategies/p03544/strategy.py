# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5\n",
    "86\n",
    "1\n",
    "2\n",
    "3\n",
    "10\n",
    "50\n",
    "85\n",
]

def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=86),
        st.sampled_from([1, 2, 85, 86]),
    ).map(lambda n: f"{n}\n")
