import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "5 1 5 2 4\n",
    "4 7 6 4 5\n",
    "48792 105960835 681218449 90629745 90632170\n",
    "491995 412925347 825318103 59999126 59999339\n",
    "3 0 0 0 1\n",
    "3 0 0 1 1\n",
    "4 0 1000000000 0 1000000000\n",
    "500000 1000000000 0 0 1\n",
    "500000 0 0 1000000000 1000000000\n",
    "6 10 3 2 2\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        n = draw(st.integers(3, 12))
        a = draw(st.integers(0, 30))
        b = draw(st.integers(0, 30))
        d = draw(st.integers(1, 10))
        c = draw(st.integers(0, d))
    elif mode == 1:
        n = draw(st.integers(3, 500000))
        a = draw(st.integers(0, 10**9))
        b = draw(st.integers(0, 10**9))
        d = draw(st.integers(1, 10**9))
        c = draw(st.integers(0, d))
    elif mode == 2:
        # near-feasible: |B-A| close to (n-1)*something in [c,d]
        n = draw(st.integers(3, 500000))
        d = draw(st.integers(1, 10**9 // max(1, n - 1) + 1))
        d = max(1, min(d, 10**9))
        gap = draw(st.integers(0, min(10, d)))
        c = d - gap
        k = draw(st.integers(0, n - 1))
        diff = k * draw(st.integers(c, d)) + draw(st.integers(-3, 3))
        diff = max(0, min(10**9, abs(diff)))
        a = draw(st.integers(0, 10**9 - diff))
        b = a + diff
        if draw(st.booleans()):
            a, b = b, a
    else:
        n = draw(st.sampled_from([3, 4, 5, 6, 499999, 500000]))
        a = draw(st.sampled_from([0, 1, 10**9, 10**9 - 1, 5]))
        b = draw(st.sampled_from([0, 1, 10**9, 10**9 - 1, 7]))
        d = draw(st.sampled_from([1, 2, 10**9, 3]))
        c = draw(st.sampled_from([0, d, max(0, d - 1)]))
    return f"{n} {a} {b} {c} {d}\n"


def inputs():
    return _gen()
