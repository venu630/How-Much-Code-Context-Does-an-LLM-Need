import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "3 2\n1 2 3\n",
    "5 10\n1 2 3 2 3\n",
    "6 1000000000000\n1 1 2 2 3 3\n",
    "11 97\n3 1 4 1 5 9 2 6 5 3 5\n",
    "1 1\n7\n",
    "1 1000000000000\n200000\n",
    "8 999999999999\n1 2 1 3 2 4 3 5\n",
    "10 3\n5 4 3 2 1 1 2 3 4 5\n",
    "7 1000000000000\n200000 1 200000 2 1 3 2\n",
    "200 1000000000000\n" + " ".join(str(i + 1) for i in range(200)) + "\n",
]


def _cycle(n, a):
    idx = {}
    last = [-1] * (n + 1)
    for i in range(n - 1, -1, -1):
        ind = idx.get(a[i], -1)
        if ind >= 0:
            last[i] = last[ind + 1]
            idx[a[i]] = -1
        else:
            last[i] = a[i]
            idx[a[i]] = i
    first = {}
    for i in range(n):
        if a[i] not in first:
            first[a[i]] = i
    loop = [0]
    seen = {0}
    ind = 0
    while True:
        nx = (first.get(last[ind], -1) + 1) % n
        if nx in seen:
            start = loop.index(nx)
            break
        loop.append(nx)
        seen.add(nx)
        ind = nx
    return start, len(loop)


def _safe(k, start, ll):
    if k - 1 >= ll:
        m = (k - start) % (ll - start)
        ii = m - 1 + start
        if m == 0:
            ii += ll
    else:
        ii = k - 1
    return 0 <= ii < ll


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    k = draw(st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=1000),
        st.integers(min_value=10**12 - 1000, max_value=10**12),
        st.integers(min_value=1, max_value=10**12),
    ))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        pool = draw(st.integers(min_value=1, max_value=max(1, min(n, 10))))
        a = draw(st.lists(st.integers(min_value=1, max_value=pool), min_size=n, max_size=n))
    elif mode == 1:
        pool = draw(st.integers(min_value=1, max_value=50))
        a = draw(st.lists(st.integers(min_value=1, max_value=pool), min_size=n, max_size=n))
    elif mode == 2:
        a = draw(st.lists(st.integers(min_value=1, max_value=200000), min_size=n, max_size=n, unique=True))
    else:
        a = draw(st.lists(st.sampled_from([1, 2, 3, 199999, 200000]), min_size=n, max_size=n))
    start, ll = _cycle(n, a)
    if not _safe(k, start, ll):
        fixed = False
        for cand in (k + 1, k - 1):
            if 1 <= cand <= 10**12 and _safe(cand, start, ll):
                k = cand
                fixed = True
                break
        if not fixed:
            k = ll
    return f"{n} {k}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
