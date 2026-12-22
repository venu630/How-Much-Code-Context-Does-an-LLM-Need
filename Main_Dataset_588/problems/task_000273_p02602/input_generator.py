import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "5 3\n96 98 95 100 20\n",
    "3 2\n1001 869120 1001\n",
    "15 7\n3 1 4 1 5 9 2 6 5 3 5 8 9 7 9\n",
    "2 1\n1 1\n",
    "2 1\n1 1000000000\n",
    "2 1\n1000000000 1\n",
    "6 5\n1000000000 1000000000 1000000000 1000000000 1000000000 1000000000\n",
    "10 1\n1 2 3 4 5 6 7 8 9 10\n",
    "8 3\n7 7 7 7 7 7 7 7\n",
    "200 100\n" + " ".join(str(10**9 - (i * 7919) % 1000) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    k = draw(st.integers(min_value=1, max_value=n - 1))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        vals = st.integers(min_value=1, max_value=10**9)
    elif mode == 1:
        vals = st.integers(min_value=1, max_value=10)
    elif mode == 2:
        vals = st.sampled_from([1, 2, 10**9, 10**9 - 1, 999999999, 500000000])
    else:
        vals = st.integers(min_value=10**9 - 1000, max_value=10**9)
    a = draw(st.lists(vals, min_size=n, max_size=n))
    return f"{n} {k}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
