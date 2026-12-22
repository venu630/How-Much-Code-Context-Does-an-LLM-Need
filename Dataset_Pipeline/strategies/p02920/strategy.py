import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, vals):
    return f"{n}\n" + " ".join(map(str, vals)) + "\n"


EXAMPLES = [
    "2\n4 2 3 1\n",
    "2\n1 2 3 1\n",
    "1\n1 1\n",
    "5\n4 3 5 3 1 2 7 8 7 4 6 3 7 2 3 6 2 7 3 2 6 7 3 4 6 7 3 4 2 5 2 3\n",
    "1\n2 1\n",
    "1\n1000000000 1000000000\n",
    _fmt(7, list(range(128, 0, -1))),
    _fmt(7, [5] * 128),
    _fmt(3, [4, 3, 3, 2, 2, 2, 2, 1]),
    _fmt(3, [4, 3, 2, 2, 2, 2, 1, 1]),
]


@st.composite
def _valid(draw, n, maxv):
    root = draw(st.integers(min_value=n + 1, max_value=max(n + 1, maxv)))
    slimes = [root]
    for t in range(1, n + 1):
        lo = n - t + 1
        new = []
        for v in slimes:
            hi = v - 1
            mode = draw(st.integers(0, 3))
            if mode == 0:
                c = hi
            elif mode == 1:
                c = lo
            else:
                c = draw(st.integers(min_value=lo, max_value=hi))
            new.append(c)
        slimes = slimes + new
    return slimes


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=7))
    size = 1 << n
    mode = draw(st.sampled_from(["valid", "valid", "mutate", "rsmall", "rlarge"]))
    maxv = draw(st.sampled_from([n + 1, n + 3, 2 * size, 1000, 10**9]))
    if mode == "valid":
        vals = draw(_valid(n, maxv))
    elif mode == "mutate":
        vals = draw(_valid(n, maxv))
        idx = draw(st.integers(0, size - 1))
        vals[idx] = draw(st.integers(min_value=1, max_value=min(10**9, max(vals) + 1)))
    elif mode == "rsmall":
        hi = draw(st.integers(min_value=1, max_value=n + 3))
        vals = draw(st.lists(st.integers(1, hi), min_size=size, max_size=size))
    else:
        vals = draw(st.lists(st.integers(1, 10**9), min_size=size, max_size=size))
    vals = draw(st.permutations(vals))
    return _fmt(n, list(vals))


def inputs():
    return _gen()
