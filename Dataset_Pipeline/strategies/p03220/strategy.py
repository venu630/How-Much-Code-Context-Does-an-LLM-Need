# MASK_UNREACHABLE
import math
import string
import itertools
from hypothesis import strategies as st, assume


def _key(t, a, h):
    return abs(1000 * (a - t) + 6 * h)


def _fmt(n, t, a, hs):
    return "%d\n%d %d\n%s\n" % (n, t, a, " ".join(map(str, hs)))


EXAMPLES = [
    "2\n12 5\n1000 2000\n",
    "3\n21 -11\n81234 94124 52141\n",
    "1\n0 0\n0\n",
    "1\n50 -60\n100000\n",
    "3\n0 0\n5 0 7\n",
    "4\n50 -60\n100000 99999 0 18333\n",
    "5\n10 10\n100000 50000 1 2 3\n",
    _fmt(200, 50, -60, [100000 - i * 7 for i in range(200)]),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 200)))
    t = draw(st.integers(0, 50))
    a = draw(st.integers(-60, t))
    target = 1000 * (t - a)  # 6H closest to target
    hstar = target // 6
    mode = draw(st.sampled_from(["full", "near", "small"]))
    if mode == "full":
        hs = draw(st.lists(st.integers(0, 100000), min_size=n, max_size=n))
    elif mode == "near":
        lo = max(0, hstar - 300)
        hi = min(100000, hstar + 300)
        hs = draw(st.lists(st.integers(lo, hi), min_size=n, max_size=n))
    else:
        hs = draw(st.lists(st.integers(0, 50), min_size=n, max_size=n))
    keys = [_key(t, a, h) for h in hs]
    m = min(keys)
    best = keys.index(m)
    # try to break ties by nudging away from target
    for i in range(n):
        if i != best and keys[i] == m:
            h = hs[i]
            if 6 * h >= target and h < 100000:
                hs[i] = h + 1
            elif 6 * h < target and h > 0:
                hs[i] = h - 1
    keys = [_key(t, a, h) for h in hs]
    m = min(keys)
    assume(keys.count(m) == 1)
    return _fmt(n, t, a, hs)


def inputs():
    return _gen()
