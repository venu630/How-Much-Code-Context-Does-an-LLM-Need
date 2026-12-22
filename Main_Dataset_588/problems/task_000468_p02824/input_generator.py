import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "6 1 2 2\n2 1 1 3 0 2\n",
    "6 1 5 2\n2 1 1 3 0 2\n",
    "10 4 8 5\n7 2 3 6 1 6 5 4 6 5\n",
    "3 1 2 1\n0 0 0\n",
    "3 1000000000 2 1\n1000000000 0 0\n",
    "5 3 4 1\n10 9 1 0 5\n",
    "2 1 1 1\n0 1000000000\n",
    "8 2 7 3\n5 5 5 5 5 5 5 5\n",
    "200 1000000000 199 1\n" + " ".join(str((i * 7919) % 1000000001) for i in range(200)) + "\n",
    "7 1 6 2\n100 50 49 48 3 2 1\n",
]


@st.composite
def _gen(draw):
    want_region = draw(st.integers(0, 3)) > 0
    if want_region:
        N = draw(st.one_of(st.integers(3, 10), st.integers(3, 200)))
        V = draw(st.integers(2, N - 1))
        P = draw(st.integers(1, V - 1))
    else:
        N = draw(st.one_of(st.integers(2, 10), st.integers(2, 200)))
        V = draw(st.integers(1, N - 1))
        P = draw(st.integers(1, N - 1))
    mkind = draw(st.integers(0, 2))
    if mkind == 0:
        M = draw(st.integers(1, 5))
    elif mkind == 1:
        M = draw(st.integers(1, 1000))
    else:
        M = draw(st.integers(1, 10**9))
    akind = draw(st.integers(0, 2))
    if akind == 0:
        hi = draw(st.integers(0, 10))
    elif akind == 1:
        hi = draw(st.integers(0, 3000))
    else:
        hi = 10**9
    A = draw(st.lists(st.integers(0, hi), min_size=N, max_size=N))
    return "%d %d %d %d\n%s\n" % (N, M, V, P, " ".join(map(str, A)))


def inputs():
    return _gen()
