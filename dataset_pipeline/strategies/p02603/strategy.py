import math
import string
import itertools
from hypothesis import strategies as st

LIMIT = 200000


def _cap(a):
    a = list(a)
    money = 1000
    for i in range(len(a) - 1):
        if a[i + 1] > a[i]:
            nm = money % a[i] + (money // a[i]) * a[i + 1]
            if nm > LIMIT:
                a[i + 1] = a[i]
            else:
                money = nm
    return a


def _fmt(a):
    return f"{len(a)}\n{' '.join(map(str, a))}\n"


EXAMPLES = [
    "7\n100 130 130 130 115 115 150\n",
    "6\n200 180 160 140 120 100\n",
    "2\n157 193\n",
    "2\n100 100\n",
    "2\n200 100\n",
    _fmt([100] * 80),
    _fmt(list(range(100, 180))),
    _fmt([100, 200, 100, 200, 100, 200]),
    _fmt(_cap([100, 100, 150, 150, 199, 120, 120, 121, 200, 101, 101, 101, 180, 180, 200] * 5)),
    _fmt([200] * 40 + [100] * 40),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=80))
    mode = draw(st.integers(min_value=0, max_value=4))
    if mode == 0:
        a = draw(st.lists(st.integers(100, 200), min_size=n, max_size=n))
    elif mode == 1:
        lo = draw(st.integers(100, 195))
        hi = draw(st.integers(lo, min(200, lo + 5)))
        a = draw(st.lists(st.integers(lo, hi), min_size=n, max_size=n))
    elif mode == 2:
        a = sorted(draw(st.lists(st.integers(100, 200), min_size=n, max_size=n)))
    elif mode == 3:
        # runs of non-decreasing segments with drops
        a = []
        cur = draw(st.integers(100, 200))
        for _ in range(n):
            a.append(cur)
            step = draw(st.integers(-30, 10))
            cur = max(100, min(200, cur + step))
    else:
        v = draw(st.integers(100, 200))
        a = [v] * n
        k = draw(st.integers(0, n))
        for _ in range(k):
            idx = draw(st.integers(0, n - 1))
            a[idx] = draw(st.integers(100, 200))
    a = _cap(a)
    return _fmt(a)


def inputs():
    return _gen()
