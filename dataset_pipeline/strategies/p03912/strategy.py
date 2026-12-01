import math
import string
import itertools
from hypothesis import strategies as st

MAXV = 100000

EXAMPLES = [
    "7 5\n3 1 4 1 5 9 2\n",
    "15 10\n1 5 6 10 11 11 11 20 21 25 25 26 99 99 99\n",
    "2 1\n1 1\n",
    "4 5\n1 1 1 4\n",
    "5 10\n1 1 1 1 9\n",
    "5 10\n1 1 9 9 9\n",
    "7 10\n1 1 11 11 9 19 29\n",
    "12 7\n1 1 1 1 8 8 15 6 6 13 3 4\n",
    "2 100000\n100000 100000\n",
    "200 6\n" + " ".join(str((i % 5) + 1 + 6 * (i % 3)) for i in range(200)) + "\n",
]


def _val(r, k, M):
    # value with residue r mod M, index k
    kmax = (MAXV - r) // M
    lo = 1 if r == 0 else 0
    k = lo + (k % (kmax - lo + 1))
    return r + M * k


@st.composite
def _small_mode(draw):
    M = draw(st.integers(3, 20))
    N = draw(st.integers(2, 200 if draw(st.booleans()) else 15))
    npairs = draw(st.integers(1, 3))
    pairs = draw(st.lists(st.integers(1, M // 2), min_size=npairs, max_size=npairs))
    residues = []
    for i in pairs:
        residues.append(i)
        residues.append(M - i)
    if draw(st.booleans()):
        residues.append(0)
    if draw(st.integers(0, 4)) == 0:
        residues.append(draw(st.integers(0, M - 1)))
    kmax_small = draw(st.integers(0, 5))
    X = []
    for _ in range(N):
        r = draw(st.sampled_from(residues))
        k = draw(st.integers(0, kmax_small))
        X.append(_val(r, k, M))
    return M, X


@st.composite
def _big_mode(draw):
    M = draw(st.one_of(st.integers(1, 100), st.integers(1, MAXV)))
    N = draw(st.integers(2, 200))
    pool_size = draw(st.integers(1, 30))
    pool = draw(st.lists(st.integers(1, MAXV), min_size=pool_size, max_size=pool_size))
    # add complements
    extra = []
    for v in pool:
        r = v % M
        cr = (M - r) % M
        extra.append(_val(cr, draw(st.integers(0, 3)), M))
    pool = pool + extra
    X = draw(st.lists(st.sampled_from(pool), min_size=N, max_size=N))
    return M, X


@st.composite
def _gen(draw):
    if draw(st.integers(0, 3)) < 3:
        M, X = draw(_small_mode())
    else:
        M, X = draw(_big_mode())
    return "%d %d\n%s\n" % (len(X), M, " ".join(map(str, X)))


def inputs():
    return _gen()
