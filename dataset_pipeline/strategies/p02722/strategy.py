import math
import string
import itertools
from hypothesis import strategies as st

MAXN = 10**12
LOW_BIG = 1 << 20


def _is_prime(n):
    # Deterministic Miller-Rabin check, used only to build test values.
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _next_prime(x):
    if x <= 2:
        return 2
    if x % 2 == 0:
        x += 1
    while not _is_prime(x):
        x += 2
    return x


def _prev_prime(x):
    # Assumes x >= 2.
    while x > 2 and not _is_prime(x):
        x -= 1
    return x


SMALL_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37,
                41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]


@st.composite
def _small_part(draw):
    k = draw(st.integers(0, 4))
    s = 1
    for _ in range(k):
        p = draw(st.sampled_from(SMALL_PRIMES))
        if s * p <= 1000:
            s *= p
    return s


@st.composite
def _big_prime_case(draw):
    # N - 1 = small * big prime, where the big prime is >= 2^20.
    s = draw(_small_part())
    hi = (MAXN - 1) // s
    if hi < LOW_BIG + 1000:
        s = 1
        hi = MAXN - 1
    x = draw(st.integers(LOW_BIG, hi - 1000))
    p = _next_prime(x)
    if s * p + 1 > MAXN:
        p = _prev_prime(hi)
    n = s * p + 1
    return n


@st.composite
def _two_prime_case(draw):
    # N - 1 = small * p * q, where p and q are primes > 100
    # and the product p * q is at least 2^20.
    s = draw(_small_part())
    p = _next_prime(draw(st.integers(101, 10**6)))
    lim = (MAXN - 1) // (s * p)
    if lim < 101:
        s = 1
        lim = (MAXN - 1) // p
    lo_q = max(101, LOW_BIG // p + 1)
    if lo_q > lim:
        lo_q = 101
    q = _next_prime(draw(st.integers(lo_q, max(lo_q, lim))))
    if s * p * q + 1 > MAXN:
        q = _prev_prime(lim)
        if q < 101:
            q = 101
            s = 1
    n = s * p * q + 1
    if n > MAXN or n < 2:
        n = 999985999950
    return n


@st.composite
def _gen(draw):
    kind = draw(st.integers(0, 9))
    if kind <= 3:
        n = draw(_big_prime_case())
    elif kind <= 5:
        n = draw(_two_prime_case())
    elif kind <= 7:
        n = draw(st.integers(2, MAXN))
    else:
        n = draw(st.integers(2, 2000))
    return "%d\n" % n


def inputs():
    return _gen()


EXAMPLES = [
    "6\n",
    "3141\n",
    "314159265358\n",
    "2\n",
    "1000000000000\n",
    "999999999990\n",
    "999985999950\n",
    "1048584\n",
    "3\n",
]
