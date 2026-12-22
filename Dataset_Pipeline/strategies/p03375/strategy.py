import math
import string
import itertools
from hypothesis import strategies as st

LO = 10**8
HI = 10**9 + 9

KNOWN_PRIMES = [
    1000000007, 1000000009, 111111113, 123456791, 998244353,
    100000007, 100000037, 100000039, 100000049, 999999937,
    999999929, 754974721, 167772161, 469762049,
]


def _is_prime(n):
    if n < 2:
        return False
    small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in small:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in [2, 3, 5, 7, 11]:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        ok = False
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                ok = True
                break
        if not ok:
            return False
    return True


def _prime_near(x):
    y = x
    while y <= HI:
        if _is_prime(y):
            return y
        y += 1
    y = x
    while y >= LO:
        if _is_prime(y):
            return y
        y -= 1
    return 1000000007


EXAMPLES = [
    "2 1000000007\n",
    "3 1000000009\n",
    "50 111111113\n",
    "2 100000007\n",
    "4 998244353\n",
    "10 999999937\n",
    "120 167772161\n",
    "200 123456791\n",
    "300 1000000009\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(min_value=2, max_value=6),
        st.integers(min_value=2, max_value=50),
        st.integers(min_value=2, max_value=200),
        st.sampled_from([2, 3, 50, 100, 199, 200]),
    ))
    if draw(st.booleans()):
        m = draw(st.sampled_from(KNOWN_PRIMES))
    else:
        x = draw(st.integers(min_value=LO, max_value=HI))
        m = _prime_near(x)
    return f"{n} {m}\n"


def inputs():
    return _gen()
