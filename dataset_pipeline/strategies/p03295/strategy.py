import math
import string
import itertools
from hypothesis import strategies as st


def _decode(idx, n):
    # map idx in [0, n(n-1)/2) to pair (a,b) with 1<=a<b<=n
    a = 1
    while True:
        cnt = n - a
        if idx < cnt:
            return a, a + 1 + idx
        idx -= cnt
        a += 1


def _fmt(n, pairs):
    lines = ["%d %d" % (n, len(pairs))]
    for a, b in pairs:
        lines.append("%d %d" % (a, b))
    return "\n".join(lines) + "\n"


@st.composite
def _gen(draw):
    small = draw(st.booleans()) and draw(st.booleans())
    if small:
        n = draw(st.integers(2, 6))
    else:
        n = draw(st.integers(2, 150))
    total = n * (n - 1) // 2
    m = draw(st.integers(1, min(200, total)))
    idxs = draw(st.lists(st.integers(0, total - 1), min_size=m, max_size=m, unique=True))
    pairs = [_decode(i, n) for i in idxs]
    return _fmt(n, pairs)


def inputs():
    return _gen()


EXAMPLES = [
    "5 2\n1 4\n2 5\n",
    "9 5\n1 8\n2 7\n3 5\n4 6\n7 9\n",
    "5 10\n1 2\n1 3\n1 4\n1 5\n2 3\n2 4\n2 5\n3 4\n3 5\n4 5\n",
    "2 1\n1 2\n",
    _fmt(20, [(a, b) for a in range(1, 21) for b in range(a + 1, 21)][:190]),
    _fmt(150, [(i, i + 1) for i in range(1, 150)]),
    _fmt(150, [(i, 151 - i) for i in range(1, 76)]),
    _fmt(150, [((i * 37) % 149 + 1, min(150, (i * 37) % 149 + 2 + (i * 13) % 20)) for i in range(0, 0)] + [(1, 150)]),
    _fmt(100, sorted(set((min(a, b), max(a, b)) for a, b in ((((i * 17) % 100) + 1, ((i * 31 + 7) % 100) + 1) for i in range(200)) if a != b))),
]
