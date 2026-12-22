import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(arr):
    return str(len(arr)) + "\n" + "".join(str(x) + "\n" for x in arr)


EXAMPLES = [
    "6\n1\n5\n4\n5\n2\n4\n",
    _fmt([1, 34, 44, 13, 30, 1, 9, 3, 7, 7, 20, 12, 2, 44, 6, 9, 44, 31, 17, 20,
          33, 18, 48, 23, 19, 31, 24, 50, 43, 15]),
    "3\n1\n1\n1\n",
    "3\n1000000000\n1000000000\n1000000000\n",
    "4\n1\n2\n3\n100\n",
    _fmt([1] * 10),
    _fmt([(i * 7919) % 1000000000 + 1 for i in range(1, 101)]),
    _fmt([1, 1000000000] * 10),
    _fmt([i for i in range(1, 51)]),
    _fmt([(i * 123457) % 999999999 + 1 for i in range(150)]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=3, max_value=120))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        arr = draw(st.lists(st.integers(1, 10), min_size=n, max_size=n))
    elif mode == 1:
        arr = draw(st.lists(st.integers(1, 1000), min_size=n, max_size=n))
    elif mode == 2:
        arr = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    else:
        v = draw(st.integers(1, 10**9))
        arr = [v] * n
    return _fmt(arr)


def inputs():
    return _gen()
