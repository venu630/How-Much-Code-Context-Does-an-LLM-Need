import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "11\n-1 2\n",
    "1\n1 0\n",
    "2\n1 0\n",
    "4\n2 0\n",
    "5\n1 2\n",
    "3\n100 -57\n",
    "1000000000\n100000 100000\n",
    "7\n-1000 -2003\n",
    "10\n-37 -41\n",
    "6\n0 -2\n",
]


@st.composite
def _gen(draw):
    kmode = draw(st.integers(0, 3))
    if kmode == 0:
        K = draw(st.integers(1, 10))
    elif kmode == 1:
        K = draw(st.integers(1, 200))
    elif kmode == 2:
        K = draw(st.integers(1, 100000))
    else:
        K = draw(st.integers(1, 10**9))

    bound = min(100000, K * 400)
    smode = draw(st.integers(0, 3))
    if smode == 0:
        b = min(bound, 3 * K + 3)
    elif smode == 1:
        b = min(bound, 30)
    else:
        b = bound
    X = draw(st.integers(-b, b))
    Y = draw(st.integers(-b, b))

    force_valid = draw(st.integers(0, 9)) < 9
    if force_valid and K % 2 == 0 and (X + Y) % 2 != 0:
        if X < 100000:
            X += 1
        else:
            X -= 1
    if X == 0 and Y == 0:
        if K % 2 == 0 and force_valid:
            X = 2 if draw(st.booleans()) else -2
        else:
            X = draw(st.sampled_from([1, -1, 2, -2]))
    return "%d\n%d %d\n" % (K, X, Y)


def inputs():
    return _gen()
