from hypothesis import strategies as st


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


def _nearest_prime(start):
    lo = 2000000
    hi = 100000000
    n = start
    while n <= hi:
        if _is_prime(n):
            return n
        n += 1
    n = start
    while n >= lo:
        if _is_prime(n):
            return n
        n -= 1
    return 99999989


EXAMPLES = [
    "1\n",
    "2\n",
    "123\n",
    "36018\n",
    "1000\n",
    "99999989\n",
    "10000019\n",
    "9999991\n",
    "99999971\n",
    "2000003\n",
]


@st.composite
def _large_prime(draw):
    start = draw(st.integers(min_value=2000000, max_value=100000000))
    p = _nearest_prime(start)
    return "%d\n" % p


@st.composite
def _small(draw):
    s = draw(st.integers(min_value=1, max_value=1000))
    return "%d\n" % s


@st.composite
def _medium(draw):
    s = draw(st.integers(min_value=1, max_value=36018))
    return "%d\n" % s


def inputs():
    return st.one_of(
        _large_prime(),
        _large_prime(),
        _large_prime(),
        _small(),
        _medium(),
    )
