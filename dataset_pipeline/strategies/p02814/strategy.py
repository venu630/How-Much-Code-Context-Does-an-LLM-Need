import math
import string
import itertools
from hypothesis import strategies as st

LIM = 10**9

EXAMPLES = [
    "2 50\n6 10\n",
    "3 100\n14 22 40\n",
    "5 1000000000\n6 6 2 6 2\n",
    "1 1\n2\n",
    "1 1000000000\n536870912\n",
    "3 1000000000\n2 4 6\n",
    "4 1000000000\n4 12 20 4\n",
    "2 1000000000\n6 12\n",
    "3 1\n2 2 2\n",
    "5 1000000000\n999999998 999999998 2 6 999999998\n",
]


def _odd_strategy(v):
    maxo = LIM // (2 ** v)
    if maxo < 1:
        maxo = 1
    k_max = (maxo - 1) // 2
    small = st.sampled_from([1, 3, 5, 7, 9, 15, 21]).filter(lambda o: o <= maxo)
    big = st.integers(0, k_max).map(lambda k: 2 * k + 1)
    if maxo >= 1:
        return st.one_of(small, big) if maxo >= 3 else st.just(1)
    return st.just(1)


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200) if draw(st.booleans()) else st.integers(1, 6))
    m = draw(st.one_of(st.integers(1, 100), st.integers(1, LIM), st.just(LIM)))
    base_v = draw(st.one_of(st.integers(1, 4), st.integers(1, 29)))
    mode = draw(st.sampled_from(["same", "same", "mixed"]))
    vals = []
    for i in range(n):
        v = base_v
        if mode == "mixed" and draw(st.integers(0, 3)) == 0:
            v = draw(st.integers(1, 29))
        o = draw(_odd_strategy(v))
        a = o * (2 ** v)
        if a > LIM:
            a = 2 ** v
        vals.append(a)
    if mode == "mixed" and n >= 2:
        # force at least one differing valuation
        idx = draw(st.integers(1, n - 1))
        v2 = draw(st.integers(1, 29).filter(lambda x: x != base_v))
        o = draw(_odd_strategy(v2))
        a = o * (2 ** v2)
        if a > LIM:
            a = 2 ** v2
        vals[idx] = a
    return "%d %d\n%s\n" % (n, m, " ".join(map(str, vals)))


def inputs():
    return _gen()
