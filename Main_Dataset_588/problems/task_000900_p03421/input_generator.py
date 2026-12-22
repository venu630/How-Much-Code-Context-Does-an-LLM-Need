import math
import string
import itertools
from hypothesis import strategies as st


def _safe(N, A, B):
    # Replicate index logic of the reference to ensure no IndexError.
    if A > N or B > N:
        return True
    if B > N - A + 1:
        return True
    lo = -(N + 1)
    hi = N
    flag = [0] * (N + 1)
    cnt = 0
    L = 1
    R = N

    def take_range(rng):
        nonlocal cnt
        for i in rng:
            if i < lo or i > hi:
                return False
            if flag[i] == 0:
                flag[i] = 1
                cnt += 1
        return True

    if A < B:
        B -= 1
        while A > 0 and B > 0 and cnt < N:
            if not take_range(range(R - A + 1, R + 1)):
                return False
            R -= A
            A -= 1
            if not take_range(range(L + B - 1, L - 1, -1)):
                return False
            L += B
            B -= 1
        if not take_range(range(L + B - 1, L - 1, -1)):
            return False
    elif A == B:
        B -= 1
        while A > 0 and B > 0 and cnt < N:
            if not take_range(range(R - A + 1, R + 1)):
                return False
            R -= A
            A -= 1
            if not take_range(range(L + B - 1, L - 1, -1)):
                return False
            L += B
            B -= 1
        if not take_range(range(R - A + 1, R + 1)):
            return False
    else:
        A -= 1
        while A > 0 and B > 0 and cnt < N:
            if not take_range(range(L + B - 1, L - 1, -1)):
                return False
            L += B
            B -= 1
            if not take_range(range(R - A + 1, R + 1)):
                return False
            R -= A
            A -= 1
        if not take_range(range(R - A + 1, R + 1)):
            return False
    return True


EXAMPLES = [
    "5 3 2\n",
    "7 7 1\n",
    "300000 300000 300000\n",
    "3 1 3\n",
    "5 2 4\n",
    "10 4 5\n",
    "1 1 1\n",
    "2 1 2\n",
    "100 3 30\n",
    "20 2 10\n",
]


@st.composite
def _target(draw):
    # A < B, B >= 2, A + B <= N + 1 -> enters region loop
    N = draw(st.integers(min_value=2, max_value=2000))
    B = draw(st.integers(min_value=2, max_value=N))
    maxA = min(B - 1, N + 1 - B)
    if maxA < 1:
        B = 2
        maxA = 1
    A = draw(st.integers(min_value=1, max_value=maxA))
    return (N, A, B)


@st.composite
def _general(draw):
    N = draw(st.integers(min_value=1, max_value=2000))
    A = draw(st.integers(min_value=1, max_value=N + 2))
    B = draw(st.integers(min_value=1, max_value=N + 2))
    return (N, A, B)


@st.composite
def _small(draw):
    N = draw(st.integers(min_value=1, max_value=30))
    A = draw(st.integers(min_value=1, max_value=31))
    B = draw(st.integers(min_value=1, max_value=31))
    return (N, A, B)


@st.composite
def _huge_invalid(draw):
    N = draw(st.integers(min_value=1, max_value=300000))
    A = draw(st.integers(min_value=1, max_value=300000))
    B = draw(st.integers(min_value=1, max_value=300000))
    if A + B <= N + 1:
        # force invalid
        A = min(300000, N + 1)
    return (N, A, B)


def inputs():
    s = st.one_of(_target(), _target(), _target(), _general(), _small(), _huge_invalid())
    s = s.filter(lambda t: _safe(*t))
    return s.map(lambda t: "%d %d %d\n" % t)
