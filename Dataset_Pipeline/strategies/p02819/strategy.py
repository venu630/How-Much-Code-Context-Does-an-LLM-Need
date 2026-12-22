# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "20\n",
    "2\n",
    "99992\n",
    "3\n",
    "4\n",
    "100000\n",
    "9\n",
    "25\n",
    "99991\n",
]

def inputs():
    special = st.sampled_from([2, 3, 4, 5, 8, 9, 24, 25, 49, 99991, 99992, 100000])
    gen = st.one_of(special, st.integers(min_value=2, max_value=100000), st.integers(min_value=2, max_value=100))
    return gen.map(lambda x: f"{x}\n")
