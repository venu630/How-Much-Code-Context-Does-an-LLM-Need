# MASK_UNREACHABLE
from hypothesis import strategies as st

# The reference program parses A, B, C with int() and only avoids crashing
# when the loop over range(N) is empty, i.e. N <= 0. So valid (cleanly
# running) inputs consist of four integer lines with N <= 0.

EXAMPLES = [
    "0\n0\n0\n0\n",
    "0\n1\n2\n3\n",
    "0\n123\n456\n789\n",
    "-1\n5\n5\n5\n",
    "0\n-7\n0\n7\n",
    "-100\n99999\n11111\n22222\n",
    "0\n100\n100\n100\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=-100, max_value=0))
    vals = draw(st.lists(st.integers(min_value=-10**9, max_value=10**9),
                         min_size=3, max_size=3))
    return "%d\n%d\n%d\n%d\n" % (n, vals[0], vals[1], vals[2])


def inputs():
    return _gen()
