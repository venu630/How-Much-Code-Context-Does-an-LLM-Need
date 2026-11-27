# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 5 4\n",
    "2 6 3\n",
    "31 41 5\n",
    "0 0 0\n",
    "50 50 50\n",
    "0 0 50\n",
    "0 50 50\n",
    "1 2 3\n",
    "49 0 0\n",
    "1 1 0\n",
]

def inputs():
    v = st.one_of(st.integers(0, 50), st.sampled_from([0, 1, 49, 50]))
    return st.tuples(v, v, v).map(lambda t: "%d %d %d\n" % t)
