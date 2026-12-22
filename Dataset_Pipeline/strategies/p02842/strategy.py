# MASK_UNREACHABLE
# The region of interest (lines 73-83) is inside dijkstra_heap, which is never called,
# so no input can reach it.
# Note: the reported ImportError comes from the reference program's own
# `from fractions import gcd`, which was removed in Python 3.9. It is raised at import
# time, before any input is read, so no input can avoid it. The inputs below are valid
# for the problem: a single integer N with 1 <= N <= 50000, followed by a newline.
from hypothesis import strategies as st

EXAMPLES = [
    "432\n",
    "1079\n",
    "1001\n",
    "1\n",
    "50000\n",
    "13\n",
    "27\n",
    "49999\n",
]


def inputs():
    n = st.one_of(
        st.integers(min_value=1, max_value=50000),
        st.integers(min_value=1, max_value=200),
        st.sampled_from([1, 2, 12, 13, 26, 27, 1079, 49999, 50000]),
    )
    return n.map(lambda x: "%d\n" % x)
