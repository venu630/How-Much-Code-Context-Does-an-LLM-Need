import hypothesis.strategies as st

EXAMPLES = [
    "4 2\n1 2 -3 -4\n",
    "4 3\n-1 -2 -3 -4\n",
    "2 1\n-1 1000000000\n",
    "10 10\n1000000000 100000000 10000000 1000000 100000 10000 1000 100 10 1\n",
    "1 1\n-5\n",
    "1 1\n0\n",
    "5 5\n-1000000000 -1000000000 -1000000000 7 3\n",
    "6 5\n-1 -2 -3 -1000000000 -999999999 -4\n",
    "3 3\n-1 0 2\n",
    "5 3\n-1000000000 -1000000000 1000000000 1000000000 -1\n",
]


def _vals(lo_big):
    if lo_big:
        return st.integers(1, 10**9)
    return st.integers(1, 10)


@st.composite
def inputs(draw):
    mode = draw(st.integers(0, 4))
    big = draw(st.booleans())
    mag = _vals(big)
    if mode == 0:
        # all negative, K odd -> region
        n = draw(st.integers(1, 200))
        k = draw(st.integers(1, n).filter(lambda x: x % 2 == 1))
        A = [-draw(mag) for _ in range(n)]
    elif mode == 1:
        # N == K, odd number of negatives, no zeros -> region
        n = draw(st.integers(1, 200))
        ng = draw(st.integers(1, n).filter(lambda x: x % 2 == 1))
        A = [-draw(mag) for _ in range(ng)] + [draw(mag) for _ in range(n - ng)]
        perm = draw(st.permutations(A))
        A = list(perm)
        k = n
    elif mode == 2:
        # near-region: all negative + maybe zeros, or mixed signs
        n = draw(st.integers(1, 200))
        k = draw(st.integers(1, n))
        A = [draw(st.one_of(st.just(0), mag.map(lambda x: -x))) for _ in range(n)]
    else:
        n = draw(st.integers(1, 200))
        k = draw(st.integers(1, n))
        A = [draw(st.one_of(st.integers(-10**9, 10**9), st.integers(-5, 5), st.just(0)))
             for _ in range(n)]
    return f"{n} {k}\n" + " ".join(map(str, A)) + "\n"
