import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, s, t, q, a):
    lines = ["%d %d %d" % (n, s, t), " ".join(map(str, q))]
    for row in a:
        lines.append(" ".join(map(str, row)))
    return "\n".join(lines) + "\n"


SAMPLE = """5 1 5
1 0 1 0 0
0 2 1 0 0
2 0 0 1 0
1 0 0 1 0
0 1 1 0 1
0 0 0 1 0
0 0 0
"""


def _complete(n, w, q, s, t, loops=False):
    a = [[(w if i != j or loops else 0) for j in range(n)] for i in range(n)]
    return _fmt(n, s, t, q, a)


def _chain(n, q, loops):
    a = [[0] * n for _ in range(n)]
    for i in range(n - 1):
        a[i][i + 1] = a[i + 1][i] = (i % 10) + 1
    if loops:
        for i in range(n):
            a[i][i] = (i % 3) + 1
    return a


EXAMPLES = [
    SAMPLE,
    "2 1 2\n0 0\n0 3\n3 0\n0 0 0\n",
    "2 2 1\n1 1\n0 0\n0 0\n0 0 0\n",
    "3 1 3\n0 0 0\n5 2 0\n2 0 7\n0 7 1\n0 0 0\n",
    _fmt(10, 1, 10, [0] * 10, _chain(10, None, True)) + "0 0 0\n",
    _fmt(12, 12, 1, [1] * 12, _chain(12, None, False)) + "0 0 0\n",
    _complete(60, 10, [i % 2 for i in range(60)], 1, 60) + "0 0 0\n",
    "4 1 2\n0 0 0 0\n0 1 0 0\n1 0 0 0\n0 0 0 4\n0 0 4 0\n"
    "3 1 3\n1 0 1\n0 1 1\n1 0 0\n1 0 0\n"
    "0 0 0\n",
    _complete(25, 1, [0] * 25, 3, 7, loops=True) + "0 0 0\n",
]


@st.composite
def _dataset(draw):
    n = draw(st.integers(2, 30))
    s = draw(st.integers(1, n))
    t = draw(st.integers(1, n - 1))
    if t >= s:
        t += 1
    qmode = draw(st.sampled_from(["rand", "all1", "all0"]))
    if qmode == "rand":
        q = draw(st.lists(st.integers(0, 1), min_size=n, max_size=n))
    elif qmode == "all1":
        q = [1] * n
    else:
        q = [0] * n
    density = draw(st.integers(0, 100))
    loop_ok = draw(st.booleans())
    maxw = draw(st.sampled_from([1, 2, 10]))
    a = [[0] * n for _ in range(n)]
    m = n * (n + 1) // 2
    us = draw(st.lists(st.integers(0, 99), min_size=m, max_size=m))
    ws = draw(st.lists(st.integers(1, maxw), min_size=m, max_size=m))
    k = 0
    for i in range(n):
        for j in range(i, n):
            if us[k] < density and (i != j or loop_ok):
                a[i][j] = a[j][i] = ws[k]
            k += 1
    connect = draw(st.integers(0, 9)) < 8
    if connect:
        mids = draw(st.lists(st.integers(1, n), max_size=min(n, 6)))
        path = [s] + mids + [t]
        for x, y in zip(path, path[1:]):
            x -= 1
            y -= 1
            if x != y and a[x][y] == 0:
                w = draw(st.integers(1, maxw))
                a[x][y] = a[y][x] = w
    return _fmt(n, s, t, q, a)


@st.composite
def _all(draw):
    k = draw(st.integers(1, 3))
    parts = [draw(_dataset()) for _ in range(k)]
    return "".join(parts) + "0 0 0\n"


def inputs():
    return _all()
