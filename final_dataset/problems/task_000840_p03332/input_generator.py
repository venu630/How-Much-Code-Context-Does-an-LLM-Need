import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "4 1 2 5\n",
    "2 5 6 0\n",
    "4 1 2 6\n",
    "3 1 2 6\n",
    "1 1 1 2\n",
    "300 300000 300000 180000000\n",
    "300 1 1 300\n",
    "10 3 3 30\n",
    "90081 33447 90629 6391049189\n",
    "100 7 5 600\n",
]

MAXV = 300000


@st.composite
def _inputs(draw):
    N = draw(st.one_of(st.integers(1, 10), st.integers(1, 300)))
    ab = st.one_of(st.integers(1, 10), st.integers(1, 1000), st.integers(1, MAXV))
    A = draw(ab)
    if draw(st.booleans()):
        B = A
    else:
        B = draw(ab)
    mode = draw(st.integers(0, 5))
    if mode <= 2:
        # target a == b branch: K = a*(A+B)
        if draw(st.booleans()):
            a = draw(st.integers(0, N // 2))
        else:
            a = draw(st.integers(0, N))
        K = a * (A + B)
    elif mode == 3:
        x = draw(st.integers(0, 2 * N + 2))
        y = draw(st.integers(0, 2 * N + 2))
        K = A * x + B * y
    elif mode == 4:
        K = draw(st.integers(0, 180000000000))
    else:
        K = draw(st.integers(0, 50))
    K = max(0, min(K, 180000000000))
    return "%d %d %d %d\n" % (N, A, B, K)


def inputs():
    return _inputs()
