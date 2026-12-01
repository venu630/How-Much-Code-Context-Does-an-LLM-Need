import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, a):
    return f"{n}\n{' '.join(map(str, a))}\n"


def _ex_big():
    n = 66
    a = [(i * 7 + (i // 3)) % 4 + 1 for i in range(3 * n)]
    return _fmt(n, a)


def _ex_pairs():
    n = 20
    a = []
    for i in range(3 * n):
        a.append((i // 2) % 3 + 1)
    return _fmt(n, a)


def _ex_mixed():
    n = 30
    a = [((i * i + 3 * i) % 5) + 1 for i in range(3 * n)]
    return _fmt(n, a)


EXAMPLES = [
    "2\n1 2 1 2 2 1\n",
    "3\n1 1 2 2 3 3 3 2 1\n",
    "3\n1 1 2 2 2 3 3 3 1\n",
    "1\n1 1 1\n",
    "2\n1 1 1 1 1 1\n",
    "2\n1 2 2 1 1 2\n",
    _ex_pairs(),
    _ex_mixed(),
    _ex_big(),
    "4\n1 2 3 4 1 2 3 4 1 2 3 4\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 9))
    if mode == 0:
        n = draw(st.integers(1, 4))
    elif mode == 1:
        n = draw(st.integers(50, 66))
    else:
        n = draw(st.integers(2, 30))
    if draw(st.integers(0, 4)) == 0:
        k = n
    else:
        k = draw(st.integers(1, min(n, 4)))
    a = draw(st.lists(st.integers(1, k), min_size=3 * n, max_size=3 * n))
    # optionally plant "pair + different" triples at positions k-1,k,k+1 (k multiple of 3)
    if n >= 2 and k >= 2 and draw(st.booleans()):
        cnt = draw(st.integers(1, n - 1))
        for _ in range(cnt):
            t = draw(st.integers(1, n - 1))
            pos = 3 * t - 1
            p = draw(st.integers(1, k))
            q = draw(st.integers(1, k).filter(lambda x, p=p: x != p))
            arr = draw(st.sampled_from([(p, p, q), (p, q, p), (q, p, p)]))
            a[pos], a[pos + 1], a[pos + 2] = arr
    return _fmt(n, a)


def inputs():
    return _gen()
