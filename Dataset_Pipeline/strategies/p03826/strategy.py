# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 5 2 7\n",
    "100 600 200 300\n",
    "1 1 1 1\n",
    "10000 10000 10000 10000\n",
    "1 10000 10000 1\n",
    "1 1 10000 10000\n",
    "10000 10000 1 1\n",
    "9999 2 3 6666\n",
]


def inputs():
    v = st.one_of(
        st.integers(min_value=1, max_value=10000),
        st.sampled_from([1, 2, 9999, 10000]),
    )
    return st.tuples(v, v, v, v).map(lambda t: "%d %d %d %d\n" % t)
