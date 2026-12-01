import math
import string
import itertools
from hypothesis import strategies as st

MAXB = 10**18
MAXC = 10**9

EXAMPLES = [
    "4 9 2 3\n",
    "10 40 6 8\n",
    "314159265358979323 846264338327950288 419716939 937510582\n",
    "1 1 1 1\n",
    "1 1000000000000000000 1 1\n",
    "1 1000000000000000000 1000000000 999999999\n",
    "1000000000000000000 1000000000000000000 1000000000 1000000000\n",
    "1 100 7 7\n",
    "999999999999999999 1000000000000000000 2 5\n",
    "1 10 1000000000 1000000000\n",
]


def _ab():
    small = st.integers(min_value=1, max_value=200)
    big = st.integers(min_value=1, max_value=MAXB)
    return st.one_of(small, big, st.sampled_from([1, 10, 10**9, 10**17, 10**18 - 1, MAXB]))


def _cd():
    return st.one_of(
        st.integers(min_value=1, max_value=20),
        st.integers(min_value=1, max_value=MAXC),
        st.sampled_from([1, 2, 10, 999999999, MAXC, 100000000]),
    )


@st.composite
def _gen(draw):
    a = draw(_ab())
    b = draw(_ab())
    if a > b:
        a, b = b, a
    if draw(st.booleans()):
        # B close to A
        d = draw(st.integers(min_value=0, max_value=1000))
        b = min(MAXB, a + d)
    c = draw(_cd())
    mode = draw(st.integers(min_value=0, max_value=4))
    if mode == 0:
        d_ = c
    elif mode == 1:
        k = draw(st.integers(min_value=1, max_value=10))
        d_ = min(MAXC, c * k)
    else:
        d_ = draw(_cd())
    if draw(st.booleans()):
        c, d_ = d_, c
    return "%d %d %d %d\n" % (a, b, c, d_)


def inputs():
    return _gen()
