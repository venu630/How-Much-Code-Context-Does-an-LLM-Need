from hypothesis import strategies as st

_BIG_PRIMES = [999999937, 1000000007 - 8, 10007, 10009, 99991, 34981, 65537]


def _fmt(coeffs):
    # coeffs: a_N, ..., a_0
    n = len(coeffs) - 1
    return str(n) + "\n" + "\n".join(str(c) for c in coeffs) + "\n"


EXAMPLES = [
    "2\n7\n-7\n14\n",
    "3\n1\n4\n1\n5\n",
    "0\n998244353\n",
    "0\n1\n",
    "0\n-6\n",
    "3\n1\n0\n-1\n0\n",
    "2\n6\n0\n0\n",
    "5\n1\n0\n0\n0\n-1\n0\n",
    "1\n999999937\n999999937\n",
    "4\n30\n-60\n90\n0\n0\n",
]


@st.composite
def _gen(draw):
    kind = draw(st.integers(min_value=0, max_value=5))
    if kind == 0:
        n = draw(st.integers(min_value=0, max_value=5))
    else:
        n = draw(st.integers(min_value=0, max_value=60))
    lim = 10**9
    if kind == 1:
        # all coefficients share a small prime factor
        g = draw(st.sampled_from([2, 3, 5, 6, 7, 11, 13, 30, 97, 210]))
        cs = [g * draw(st.integers(min_value=-(lim // g), max_value=lim // g)) for _ in range(n + 1)]
    elif kind == 2:
        # multiple of x^p - x
        p = draw(st.sampled_from([2, 3, 5, 7]))
        n = max(n, p)
        cs = [0] * (n + 1)
        k = draw(st.integers(min_value=1, max_value=1000))
        # coefficient of x^p and x^1: index i -> degree n - i
        cs[n - p] += k
        cs[n - 1] -= k
        extra = draw(st.integers(min_value=1, max_value=7))
        cs = [c * extra for c in cs]
    elif kind == 3:
        # large prime factor
        g = draw(st.sampled_from(_BIG_PRIMES))
        cs = [g * draw(st.integers(min_value=-(lim // g), max_value=lim // g)) for _ in range(n + 1)]
    elif kind == 4:
        # trailing zeros (zero constant term)
        cs = [draw(st.integers(min_value=-1000, max_value=1000)) for _ in range(n + 1)]
        z = draw(st.integers(min_value=0, max_value=n))
        for i in range(n + 1 - z, n + 1):
            cs[i] = 0
    else:
        cs = [draw(st.integers(min_value=-lim, max_value=lim)) for _ in range(n + 1)]
    if cs[0] == 0:
        cs[0] = draw(st.sampled_from([1, -1, 2, 6, 30, 999999937]))
    return _fmt(cs)


def inputs():
    return _gen()
