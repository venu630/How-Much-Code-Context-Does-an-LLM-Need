# MASK_UNREACHABLE
import math
from hypothesis import strategies as st

EXAMPLES = [
    "700 300 200\n500 200 300\n500 200 500\n275 110 330\n275 110 385\n648 375 4002\n3 1 10000\n0 0 0\n",
    "1 2 1\n0 0 0\n",
    "10000 9999 50000\n0 0 0\n",
    "2 1 50000\n0 0 0\n",
    "10000 5000 50000\n0 0 0\n",
    "9999 10000 1\n1 10000 49999\n0 0 0\n",
    "6 4 2\n4 6 50000\n0 0 0\n",
]


@st.composite
def _dataset(draw):
    a = draw(st.one_of(st.integers(1, 10000), st.integers(1, 20), st.sampled_from([1, 9999, 10000])))
    b = draw(st.one_of(st.integers(1, 10000), st.integers(1, 20), st.sampled_from([1, 9999, 10000])))
    if a == b:
        b = a + 1 if a < 10000 else a - 1
    g = math.gcd(a, b)
    kmax = 50000 // g
    k = draw(st.one_of(st.integers(1, kmax), st.sampled_from([1, kmax])))
    d = g * k
    return "%d %d %d\n" % (a, b, d)


@st.composite
def _input(draw):
    ds = draw(st.lists(_dataset(), min_size=1, max_size=5))
    return "".join(ds) + "0 0 0\n"


def inputs():
    return _input()
