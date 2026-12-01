import math
import string
import itertools
from hypothesis import strategies as st

MAXN = 10**10

EXAMPLES = [
    "10000\n",
    "1000003\n",
    "9876543210\n",
    "1\n",
    "2\n",
    "10000000000\n",
    "9999999967\n",
    "6469693230\n",
    "8589934592\n",
    "999966000289\n"[:0] + "9999800001\n",
]


@st.composite
def _smooth(draw):
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 97, 101, 9973]
    n = 1
    k = draw(st.integers(min_value=0, max_value=30))
    for _ in range(k):
        p = draw(st.sampled_from(primes))
        if n * p > MAXN:
            break
        n *= p
    return n


@st.composite
def _prime_power(draw):
    p = draw(st.sampled_from([2, 3, 5, 7, 11, 13, 31, 37, 101, 997, 99991, 1000003]))
    n = 1
    e = draw(st.integers(min_value=1, max_value=33))
    for _ in range(e):
        if n * p > MAXN:
            break
        n *= p
    return n


@st.composite
def _semiprime_like(draw):
    a = draw(st.integers(min_value=1, max_value=100000))
    b = draw(st.integers(min_value=1, max_value=MAXN // a))
    return a * b


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(min_value=1, max_value=MAXN),
        st.integers(min_value=1, max_value=1000),
        st.integers(min_value=MAXN - 1000, max_value=MAXN),
        _smooth(),
        _prime_power(),
        _semiprime_like(),
        st.sampled_from([1, 2, 10, 99, 100, 9999, 10000, 1000003, 9999999967, 9876543210]),
    ))
    n = max(1, min(MAXN, n))
    return f"{n}\n"


def inputs():
    return _gen()
