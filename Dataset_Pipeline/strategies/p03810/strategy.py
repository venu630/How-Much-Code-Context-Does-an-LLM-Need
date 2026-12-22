# MASK_UNREACHABLE
from hypothesis import strategies as st
import math

EXAMPLES = [
    "3\n3 6 7\n",
    "4\n1 2 4 8\n",
    "5\n7 8 8 8 8\n",
    "1\n1\n",
    "2\n1 1\n",
    "2\n999999999 1000000000\n",
    "6\n6 10 15 30 1 1\n",
    "3\n999999937 2 3\n",
    "10\n2 3 4 5 6 7 8 9 10 11\n",
]


def _fix(vals):
    g = 0
    for v in vals:
        g = math.gcd(g, v)
    return [v // g for v in vals]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=100))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        elem = st.integers(min_value=1, max_value=20)
    elif mode == 1:
        elem = st.integers(min_value=1, max_value=1000)
    elif mode == 2:
        elem = st.integers(min_value=1, max_value=10**6)
    else:
        elem = st.one_of(
            st.integers(min_value=1, max_value=100),
            st.integers(min_value=10**8, max_value=10**9),
        )
    vals = draw(st.lists(elem, min_size=n, max_size=n))
    vals = _fix(vals)
    return "%d\n%s\n" % (n, " ".join(map(str, vals)))


def inputs():
    return _gen()
