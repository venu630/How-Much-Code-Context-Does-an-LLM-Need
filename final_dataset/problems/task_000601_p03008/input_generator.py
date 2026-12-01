import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "1\n1 1 1\n1 1 1\n",
    "20\n10 10 10\n10 10 10\n",
    "20\n1 1 1\n10 10 10\n",
    "1\n10 10 10\n1 1 1\n",
    "10\n3 5 7\n4 6 9\n",
    "20\n1 2 3\n3 2 1\n",
    "19\n2 3 5\n7 9 10\n",
    "10\n7 3 4\n1 1 1\n",
]


def _val():
    return st.one_of(
        st.integers(1, 5),
        st.integers(1, 10),
        st.sampled_from([1, 2, 9, 10]),
    )


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 20), st.sampled_from([1, 20])))
    a = [draw(_val()) for _ in range(3)]
    b = [draw(_val()) for _ in range(3)]
    return "%d\n%d %d %d\n%d %d %d\n" % (n, a[0], a[1], a[2], b[0], b[1], b[2])


def inputs():
    return _gen()
