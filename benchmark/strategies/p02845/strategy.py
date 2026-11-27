import math
import string
import itertools
from hypothesis import strategies as st


def _from_colors(colors):
    cnt = [0, 0, 0]
    out = []
    for c in colors:
        out.append(cnt[c])
        cnt[c] += 1
    return out


def _fmt(a):
    return "%d\n%s\n" % (len(a), " ".join(map(str, a)))


@st.composite
def _valid(draw):
    n = draw(st.integers(1, 200))
    mode = draw(st.sampled_from(["uniform", "two", "one", "cyclic"]))
    if mode == "uniform":
        colors = draw(st.lists(st.integers(0, 2), min_size=n, max_size=n))
    elif mode == "two":
        colors = draw(st.lists(st.integers(0, 1), min_size=n, max_size=n))
    elif mode == "one":
        colors = [0] * n
    else:
        colors = [i % 3 for i in range(n)]
    return _fmt(_from_colors(colors))


@st.composite
def _perturbed(draw):
    n = draw(st.integers(1, 200))
    colors = draw(st.lists(st.integers(0, 2), min_size=n, max_size=n))
    a = _from_colors(colors)
    k = draw(st.integers(1, 3))
    for _ in range(k):
        i = draw(st.integers(0, n - 1))
        a[i] = draw(st.integers(0, n - 1))
    return _fmt(a)


@st.composite
def _random(draw):
    n = draw(st.integers(1, 200))
    hi = draw(st.sampled_from([0, 1, 2, n - 1]))
    hi = min(hi, n - 1)
    a = draw(st.lists(st.integers(0, hi), min_size=n, max_size=n))
    return _fmt(a)


def inputs():
    return st.one_of(_valid(), _valid(), _perturbed(), _random())


EXAMPLES = [
    "6\n0 1 2 3 4 5\n",
    "3\n0 0 0\n",
    "54\n0 0 1 0 1 2 1 2 3 2 3 3 4 4 5 4 6 5 7 8 5 6 6 7 7 8 8 9 9 10 10 11 9 12 10 13 14 11 11 12 12 13 13 14 14 15 15 15 16 16 16 17 17 17\n",
    "1\n0\n",
    "4\n0 0 0 0\n",
    "5\n0 0 1 1 2\n",
    "3\n1 0 0\n",
    _fmt(_from_colors([i % 3 for i in range(200)])),
    _fmt(_from_colors([(i * 7 + i // 5) % 3 for i in range(150)])),
]
