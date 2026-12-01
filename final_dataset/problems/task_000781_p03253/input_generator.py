import math
import string
import itertools
from hypothesis import strategies as st

SMALL_PRIMES = [2, 3, 5, 7, 11, 13, 97, 997]
MID_PRIMES = [1009, 1013, 1019, 1021, 7919, 10007, 10009, 65537]
BIG_PRIMES = [100003, 999983, 1000003, 999999937, 999999929]

EXAMPLES = [
    "2 6\n",
    "3 12\n",
    "100000 1000000000\n",
    "1 999999937\n",
    "100000 999999937\n",
    "5 1026157\n",          # 1009*1013 composite cofactor -> MR returns False
    "7 210000630\n",        # 2*3*5*7*1000003
    "1 1\n",
    "100000 100160063\n",   # 10007*10009
    "3 1018081\n",          # 1009^2
]


@st.composite
def _built_m(draw):
    m = 1
    kind = draw(st.integers(0, 2))
    if kind == 0:
        m = draw(st.sampled_from(BIG_PRIMES))
    elif kind == 1:
        a = draw(st.sampled_from(MID_PRIMES))
        b = draw(st.sampled_from(MID_PRIMES))
        m = a * b
        c = draw(st.sampled_from(MID_PRIMES))
        if m * c <= 10**9 and draw(st.booleans()):
            m *= c
    else:
        m = draw(st.sampled_from(BIG_PRIMES + MID_PRIMES))
    # multiply by small primes while staying within bound
    k = draw(st.integers(0, 8))
    for _ in range(k):
        p = draw(st.sampled_from(SMALL_PRIMES))
        if m * p <= 10**9:
            m *= p
    return m


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(1, 10),
        st.integers(1, 100000),
        st.sampled_from([1, 2, 100000, 99999]),
    ))
    m = draw(st.one_of(
        _built_m(),
        _built_m(),
        _built_m(),
        st.integers(1, 10**9),
        st.integers(1, 1000),
        st.sampled_from([1, 2, 10**9, 999999937, 536870912]),
    ))
    return f"{n} {m}\n"


def inputs():
    return _gen()
