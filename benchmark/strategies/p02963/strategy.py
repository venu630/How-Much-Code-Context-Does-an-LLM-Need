import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "3\n",
    "1\n",
    "100\n",
    "500000000\n",
    "500000001\n",
    "1000000000\n",
    "2\n",
    "999999999\n",
    "311114770564041497\n",
    "1000000000000000000\n",
]


def inputs():
    small = st.integers(min_value=1, max_value=1000)
    mid = st.integers(min_value=1, max_value=500000000)
    upper = st.integers(min_value=500000001, max_value=1000000000)
    boundary = st.sampled_from([1, 2, 3, 4, 100, 499999999, 500000000,
                                500000001, 999999999, 1000000000])
    s = st.one_of(small, mid, mid, upper, boundary)
    return s.map(lambda v: "%d\n" % v)
