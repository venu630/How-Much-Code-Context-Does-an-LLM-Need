import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "3\n2 3 4\n",
    "5\n12 12 12 12 12\n",
    "3\n1000000 999999 999998\n",
    "1\n1\n",
    "1\n1000000\n",
    "2\n999983 999979\n",
    "6\n999983 999979 999961 999959 999953 1000000\n",
    "4\n1 2 3 4\n",
    "10\n524288 531441 390625 823543 966289 999958 720720 997 991 1000000\n",
    "8\n4 9 25 49 121 169 289 361\n",
]

_BIG_PRIMES = [999983, 999979, 999961, 999959, 999953, 999931, 999917, 999907,
               499979, 333331, 7919, 104729, 997, 991, 983]
_SMALL_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59,
                 61, 67, 71, 73, 79, 83, 89, 97, 101, 103]


@st.composite
def _smooth(draw):
    v = 1
    for _ in range(draw(st.integers(1, 8))):
        p = draw(st.sampled_from(_SMALL_PRIMES))
        if v * p > 10**6:
            break
        v *= p
    return v


@st.composite
def _prime_times(draw):
    p = draw(st.sampled_from(_BIG_PRIMES))
    m = draw(st.integers(1, max(1, 10**6 // p)))
    return p * m


_value = st.one_of(
    st.integers(1, 10**6),
    st.integers(4, 10**6),
    st.integers(1, 50),
    st.integers(999000, 10**6),
    _smooth(),
    _prime_times(),
    st.sampled_from(_BIG_PRIMES),
)


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        v = draw(_value)
        arr = [v] * n
    elif mode == 1:
        pool = draw(st.lists(_value, min_size=1, max_size=5))
        arr = [draw(st.sampled_from(pool)) for _ in range(n)]
    else:
        arr = draw(st.lists(_value, min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, arr))}\n"


def inputs():
    return _gen()
