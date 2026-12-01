import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "3\n7 6 8\n",
    "3\n12 15 18\n",
    "2\n1000000000 1000000000\n",
    "4\n6 9 12 7\n",
    "5\n1 1 1 1 1\n",
    "8\n10 20 30 40 50 60 70 3\n",
    "7\n1000000000 999999999 1000000000 500000000 250000000 1000000000 2\n",
    "2\n1 1000000000\n",
    "16\n" + " ".join(str(12 * (i + 1)) for i in range(15)) + " 5\n",
    "13\n" + " ".join(str(7 * (i % 5 + 1)) for i in range(13)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 3), st.integers(4, 20), st.integers(4, 200)))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        a = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    else:
        g = draw(st.one_of(st.integers(1, 30), st.integers(1, 10**6), st.integers(1, 10**9)))
        lim = max(1, 10**9 // g)
        mult_hi = min(lim, draw(st.sampled_from([5, 100, 10**9])))
        a = [g * m for m in draw(st.lists(st.integers(1, mult_hi), min_size=n, max_size=n))]
        if mode >= 2:
            # one bad element
            idx = draw(st.integers(0, n - 1))
            a[idx] = draw(st.integers(1, 10**9))
    return str(n) + "\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
