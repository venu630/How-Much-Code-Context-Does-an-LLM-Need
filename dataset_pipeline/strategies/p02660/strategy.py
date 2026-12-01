import math
from hypothesis import strategies as st

SMALL_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
MEDIUM_PRIMES = [101, 997, 7919, 104729, 1299709, 15485863, 179424673, 1000000007, 998244353]

LIMIT = 10**12

EXAMPLES = [
    "24\n",
    "1\n",
    "64\n",
    "1000000007\n",
    "997764507000\n",
    "2\n",
    "1000000000000\n",
    "549755813888\n",
    "963761198400\n",
    "3\n",
]


@st.composite
def smooth(draw):
    k = draw(st.integers(1, 6))
    n = 1
    for _ in range(k):
        p = draw(st.sampled_from(SMALL_PRIMES))
        e = draw(st.integers(1, 15))
        for _ in range(e):
            if n * p > LIMIT:
                break
            n *= p
    return n


@st.composite
def with_medium_prime(draw):
    p = draw(st.sampled_from(MEDIUM_PRIMES))
    m = draw(st.integers(1, LIMIT // p))
    m = min(m, draw(st.integers(1, 1000)))
    return p * m


@st.composite
def two_primes(draw):
    a = draw(st.sampled_from(SMALL_PRIMES + MEDIUM_PRIMES[:4]))
    b = draw(st.sampled_from(SMALL_PRIMES + MEDIUM_PRIMES[:4]))
    return a * b


def inputs():
    s = st.one_of(
        st.integers(1, 10**6),
        st.integers(1, 10**10),
        smooth(),
        with_medium_prime(),
        two_primes(),
        st.sampled_from([1, 2, 3, 4, 6, 8, 12, 16, 30, 36, 64, 720720]),
    )
    return s.map(lambda n: f"{n}\n")
