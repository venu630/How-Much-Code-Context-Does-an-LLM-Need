# MASK_UNREACHABLE
import math
from hypothesis import strategies as st

LIMIT = 10**18
PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]


def _fmt(ts):
    return str(len(ts)) + "\n" + "".join(str(x) + "\n" for x in ts)


EXAMPLES = [
    "2\n2\n3\n",
    "5\n2\n5\n10\n1000000000000000000\n1000000000000000000\n",
    "1\n1\n",
    "1\n1000000000000000000\n",
    "3\n1\n1\n1\n",
    "2\n999999999999999989\n1\n",
    "4\n4\n6\n8\n12\n",
    _fmt([2**i for i in range(60)] + [1] * 40),
    "3\n1000000007\n998244353\n1000003\n",
]


@st.composite
def _divisor_mode(draw):
    exps = {}
    L = 1
    for p in PRIMES:
        e = draw(st.integers(0, 8))
        while e > 0 and L * p**e > LIMIT:
            e -= 1
        exps[p] = e
        L *= p**e
    n = draw(st.integers(1, 100))
    ts = []
    for _ in range(n):
        v = 1
        for p in PRIMES:
            if exps[p] > 0:
                v *= p ** draw(st.integers(0, exps[p]))
        ts.append(v)
    return ts


@st.composite
def _small_mode(draw):
    n = draw(st.integers(1, 100))
    hi = draw(st.sampled_from([10, 100, 10**4, 10**6, 10**9]))
    ts = []
    cur = 1
    for _ in range(n):
        x = draw(st.integers(1, hi))
        nl = cur * x // math.gcd(cur, x)
        if nl > LIMIT:
            x = math.gcd(cur, x)
            nl = cur
        cur = nl
        ts.append(x)
    return ts


@st.composite
def _big_mode(draw):
    X = draw(st.integers(1, LIMIT))
    n = draw(st.integers(1, 100))
    divs = [d for d in range(1, 31) if X % d == 0]
    ts = []
    for _ in range(n):
        d = draw(st.sampled_from(divs))
        ts.append(X // d)
    return ts


@st.composite
def _gen(draw):
    ts = draw(st.one_of(_divisor_mode(), _small_mode(), _big_mode()))
    return _fmt(ts)


def inputs():
    return _gen()
