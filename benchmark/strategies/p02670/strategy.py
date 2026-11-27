import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, perm):
    return f"{n}\n" + " ".join(map(str, perm)) + "\n"


def _depth(n, p):
    h = (p - 1) // n
    w = (p - 1) % n
    return min(h, n - 1 - h, w, n - 1 - w)


EXAMPLES = [
    "3\n1 3 7 9 5 4 8 6 2\n",
    "4\n6 7 1 4 13 16 10 9 5 11 12 14 15 2 3 8\n",
    "6\n11 21 35 22 7 36 27 34 8 20 15 13 16 1 24 3 2 17 26 9 18 32 31 23 19 14 4 25 10 29 28 33 12 6 5 30\n",
    _fmt(2, [1, 2, 3, 4]),
    _fmt(2, [4, 3, 2, 1]),
    _fmt(14, [((i * 3) % 196) + 1 for i in range(196)]),
    _fmt(5, sorted(range(1, 26), key=lambda p: (-_depth(5, p), p))),
    _fmt(10, list(range(100, 0, -1))),
    _fmt(14, list(range(1, 197))),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 5), st.integers(2, 14)))
    total = n * n
    mode = draw(st.integers(0, 5))
    if mode <= 1:
        perm = draw(st.permutations(list(range(1, total + 1))))
    elif mode == 2:
        perm = list(range(1, total + 1))
    elif mode == 3:
        perm = list(range(total, 0, -1))
    elif mode == 4:
        # center first (deepest seats first)
        perm = sorted(range(1, total + 1), key=lambda p: (-_depth(n, p), p))
    else:
        # edge first, then random swaps
        perm = sorted(range(1, total + 1), key=lambda p: (_depth(n, p), p))
        k = draw(st.integers(0, 10))
        for _ in range(k):
            i = draw(st.integers(0, total - 1))
            j = draw(st.integers(0, total - 1))
            perm[i], perm[j] = perm[j], perm[i]
    return _fmt(n, list(perm))


def inputs():
    return _gen()
