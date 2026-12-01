import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "1\n5\n",
    "2\n1 2\n",
    "2\n2 1\n",
    "2\n1000000000 1\n",
    "5\n5 4 3 2 1\n",
    "4\n3 1 4 1\n",
    "8\n1 1 1 1 1 1 1 1\n",
    "6\n1000000000 1 1000000000 1 1000000000 1\n",
    "10\n" + " ".join(str(10 ** 9 - i * 100000000) for i in range(10)) + "\n",
    "200\n" + " ".join(str(1000000000 - i * 4999999) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(min_value=1, max_value=3),
        st.integers(min_value=2, max_value=10),
        st.integers(min_value=2, max_value=200),
    ))
    mode = draw(st.integers(min_value=0, max_value=4))
    if mode == 0:
        vals = draw(st.lists(st.integers(min_value=1, max_value=10), min_size=n, max_size=n))
    elif mode == 1:
        vals = draw(st.lists(st.integers(min_value=1, max_value=10 ** 9), min_size=n, max_size=n))
    elif mode == 2:
        vals = draw(st.lists(st.integers(min_value=1, max_value=10 ** 9), min_size=n, max_size=n))
        vals.sort(reverse=True)
    elif mode == 3:
        vals = draw(st.lists(st.sampled_from([1, 2, 3, 4, 5, 16, 64, 10 ** 9, 999999999]),
                             min_size=n, max_size=n))
    else:
        vals = draw(st.lists(st.integers(min_value=1, max_value=1000), min_size=n, max_size=n))
        vals.sort(reverse=draw(st.booleans()))
    return str(n) + "\n" + " ".join(map(str, vals)) + "\n"


def inputs():
    return _gen()
