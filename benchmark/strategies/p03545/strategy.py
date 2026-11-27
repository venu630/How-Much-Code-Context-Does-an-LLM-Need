# MASK_UNREACHABLE
# The Dijkstra class in the reference program is never instantiated, so its loop cannot run.
# Note: the ImportError comes from `from fractions import gcd`, which is removed in Python 3.9+.
# It happens at import time, before stdin is read, so no input can avoid it.
# This module only generates valid inputs for the problem.
from hypothesis import strategies as st
import itertools


def _solvable(a, b, c, d):
    for s1, s2, s3 in itertools.product((1, -1), repeat=3):
        if a + s1 * b + s2 * c + s3 * d == 7:
            return True
    return False


def _valid_list():
    res = []
    for a, b, c, d in itertools.product(range(10), repeat=4):
        if _solvable(a, b, c, d):
            res.append("%d%d%d%d" % (a, b, c, d))
    return res


EXAMPLES = [
    "1222\n",
    "0290\n",
    "3242\n",
    "7000\n",
    "0007\n",
    "9119\n",
    "9902\n",
    "0916\n",
    "1600\n",
]


def inputs():
    vals = _valid_list()
    return st.sampled_from(vals).map(lambda s: s + "\n")
