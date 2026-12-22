import math
import string
import itertools
from hypothesis import strategies as st

MAXN = 10 ** 15
LOW = 2152302898747


def _is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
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
    if x <= 2:
        return 2
    if x % 2 == 0:
        x -= 1
    while x > 2 and not _is_prime(x):
        x -= 2
    return x


EXAMPLES = [
    "11\n",
    "20200920\n",
    "1\n",
    "999999999999989\n",
    "1000000000000000\n",
    "999999999999999\n",
    "3474749660383\n",
    "341550071728321\n",
    "2\n",
    "999999866000004473\n"[:0] + "999962000357\n",
]


@st.composite
def _large_prime(draw):
    x = draw(st.integers(min_value=LOW, max_value=MAXN))
    p = _prev_prime(x)
    if p < LOW:
        p = _next_prime(LOW)
    return p


@st.composite
def _prime_times_small(draw):
    mult = draw(st.sampled_from([1, 2, 3, 4, 5, 6, 8, 12, 16, 30, 64, 128, 210, 256]))
    hi = MAXN // mult
    if hi < LOW:
        mult = 1
        hi = MAXN
    x = draw(st.integers(min_value=LOW, max_value=hi))
    p = _prev_prime(x)
    if p < LOW:
        p = _next_prime(LOW)
        if p * mult > MAXN:
            mult = 1
    return p * mult


@st.composite
def _semiprime(draw):
    a = draw(st.integers(min_value=1000, max_value=31622776))
    p = _next_prime(a)
    hi = MAXN // p
    b = draw(st.integers(min_value=2, max_value=max(2, hi)))
    q = _prev_prime(b)
    n = p * q
    if n > MAXN or n < 1:
        n = p
    return n


@st.composite
def _gen(draw):
    kind = draw(st.integers(min_value=0, max_value=6))
    if kind == 0:
        n = draw(st.integers(min_value=1, max_value=1000))
    elif kind == 1:
        n = draw(st.integers(min_value=1, max_value=MAXN))
    elif kind == 2:
        n = draw(st.integers(min_value=LOW, max_value=MAXN))
    elif kind == 3:
        n = draw(_large_prime())
    elif kind == 4:
        n = draw(_prime_times_small())
    elif kind == 5:
        n = draw(_semiprime())
    else:
        n = draw(st.integers(min_value=MAXN - 1000, max_value=MAXN))
    n = max(1, min(MAXN, n))
    return "%d\n" % n


def inputs():
    return _gen()
