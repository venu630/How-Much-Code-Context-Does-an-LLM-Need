# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "600\n300\n220\n420\n",
    "555\n555\n400\n200\n",
    "549\n817\n715\n603\n",
    "1\n1\n1\n1\n",
    "1000\n1000\n1000\n1000\n",
    "1\n1000\n1000\n1\n",
    "1000\n1\n1\n1000\n",
]


def inputs():
    v = st.one_of(st.integers(1, 1000), st.sampled_from([1, 2, 999, 1000]))
    return st.tuples(v, v, v, v).map(lambda t: "\n".join(map(str, t)) + "\n")
