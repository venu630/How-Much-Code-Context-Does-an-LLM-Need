# MASK_UNREACHABLE
# The reference program fails at import time with `from fractions import gcd`,
# which was removed in Python 3.9+. The error happens before stdin is read,
# so no input can avoid it.
# The region of interest (lines 92-102) is inside dijkstra_heap, which is never called.
from hypothesis import strategies as st

EXAMPLES = [
    "2 4 6\n",
    "2 5 6\n",
    "3 2 1\n",
    "1 1 1\n",
    "100 100 100\n",
    "1 50 99\n",
    "100 1 100\n",
    "1 100 1\n",
    "99 50 1\n",
    "1 2 4\n",
]


@st.composite
def _ap(draw):
    b = draw(st.integers(min_value=1, max_value=100))
    maxd = min(b - 1, 100 - b)
    d = draw(st.integers(min_value=-maxd, max_value=maxd))
    return f"{b - d} {b} {b + d}\n"


@st.composite
def _rand(draw):
    v = st.integers(min_value=1, max_value=100)
    return f"{draw(v)} {draw(v)} {draw(v)}\n"


def inputs():
    return st.one_of(_ap(), _rand())
