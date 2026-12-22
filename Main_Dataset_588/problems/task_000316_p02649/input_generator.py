import math
import string
import itertools
from hypothesis import strategies as st

FULL = (1 << 18) - 1

EXAMPLES = [
    "3 3 0 3\n1 2 3\n",
    "5 3 1 7\n3 4 9 1 5\n",
    "5 4 0 15\n3 4 9 1 5\n",
    "1 1 0 0\n0\n",
    "1 1 5 5\n5\n",
    "2 2 3 1\n1 3\n",
    "4 2 262143 0\n0 1 2 262143\n",
    "50 50 0 1023\n" + " ".join(str(i * 20) for i in range(50)) + "\n",
    "50 25 131072 132095\n" + " ".join(str(131072 | (i * 13 % 1024)) for i in range(50)) + "\n",
    "6 3 0 262143\n1 2 4 8 16 32\n".replace("262143", "1023"),
]


def _spread(x, positions):
    r = 0
    for k, p in enumerate(positions):
        if (x >> k) & 1:
            r |= 1 << p
    return r


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 4))
    if mode == 0:
        # S not subset of T -> ans = 0 branch
        S = draw(st.integers(0, FULL))
        T = draw(st.integers(0, FULL))
        if S & ~T & FULL == 0:
            cand = [b for b in range(18) if not (T >> b) & 1]
            if not cand:
                T = T & ~(1 << draw(st.integers(0, 17)))
                cand = [b for b in range(18) if not (T >> b) & 1]
            S |= 1 << draw(st.sampled_from(cand))
        positions = []
    else:
        f = draw(st.integers(0, 10))
        positions = sorted(draw(st.lists(st.integers(0, 17), min_size=f, max_size=f, unique=True)))
        rest = [b for b in range(18) if b not in positions]
        smask = 0
        for b in rest:
            if draw(st.booleans()):
                smask |= 1 << b
        S = smask
        T = smask | _spread((1 << len(positions)) - 1, positions)
    f = len(positions)
    good = st.integers(0, (1 << f) - 1).map(lambda x: S | _spread(x, positions))
    rnd = st.integers(0, FULL)
    near = st.tuples(good, st.integers(0, 17)).map(lambda t: t[0] ^ (1 << t[1]))
    elem = st.one_of(good, good, good, rnd, near)
    A = draw(st.lists(elem, min_size=1, max_size=50, unique=True))
    n = len(A)
    K = draw(st.one_of(st.just(n), st.just(1), st.integers(1, n)))
    return f"{n} {K} {S} {T}\n" + " ".join(map(str, A)) + "\n"


def inputs():
    return _gen()
