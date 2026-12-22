# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "9 12\n",
    "19 0\n",
    "23 2\n",
    "0 0\n",
    "23 23\n",
    "0 23\n",
    "12 12\n",
    "1 23\n",
]


def inputs():
    v = st.one_of(st.integers(0, 23), st.sampled_from([0, 1, 12, 22, 23]))
    return st.tuples(v, v).map(lambda t: f"{t[0]} {t[1]}\n")
