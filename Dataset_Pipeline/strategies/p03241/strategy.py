import math
import hypothesis.strategies as st

SMALL_PRIMES = [p for p in range(2, 101) if all(p % d for d in range(2, int(p ** 0.5) + 1))]


def _is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def _next_prime(n):
    while not _is_prime(n):
        n += 1
    return n


EXAMPLES = [
    "3 14\n",
    "10 123\n",
    "100000 1000000000\n",
    "1 1065023\n",          # 1031*1033 -> rho path
    "5 100160063\n",        # 10007*10009 -> rho path
    "100000 901440567\n",   # 9*10007*10009 -> rho path
    "1 1\n",
    "100000 100000\n",
    "7 1000000000\n",
    "3 1050299\n",          # 101*10399
]


@st.composite
def _rho_input(draw):
    p = _next_prime(draw(st.integers(101, 29900)))
    lo = max(p + 1, -(-(1 << 20) // p))
    hi = 10 ** 9 // p - 2000
    q = _next_prime(draw(st.integers(lo, hi)))
    pq = p * q
    limit = 10 ** 9 // pq
    k = 1
    factors = draw(st.lists(st.sampled_from(SMALL_PRIMES), max_size=8))
    for f in factors:
        if k * f <= limit:
            k *= f
    M = k * pq
    N = draw(st.one_of(st.integers(1, min(100000, M)), st.just(1), st.just(min(100000, M))))
    return f"{N} {M}\n"


@st.composite
def _general_input(draw):
    M = draw(st.one_of(st.integers(1, 10 ** 9), st.integers(1, 1000), st.just(10 ** 9)))
    N = draw(st.one_of(st.integers(1, min(100000, M)), st.just(1), st.just(min(100000, M))))
    return f"{N} {M}\n"


def inputs():
    return st.one_of(_rho_input(), _rho_input(), _rho_input(), _general_input())
