import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "4 6\n2 1\n3 4\n4 10\n3 4\n",
    "4 6\n2 1\n3 7\n4 10\n3 6\n",
    "4 10\n1 100\n1 100\n1 100\n1 100\n",
    "4 1\n10 100\n10 100\n10 100\n10 100\n",
    "1 1\n1 1\n",
    "1 1000000000\n1000000000 10000000\n",
    "3 5\n999999997 5\n1000000000 7\n999999998 3\n",
    "8 20\n3 5\n4 6\n5 7\n6 8\n3 9\n4 1\n5 2\n6 3\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 8), st.integers(1, 100)))
    wk = draw(st.integers(0, 3))
    if wk == 0:
        w1 = draw(st.integers(1, 10))
    elif wk == 1:
        w1 = draw(st.integers(10**9 - 3, 10**9))
    else:
        w1 = draw(st.integers(1, 10**9 - 3))
    maxoff = min(3, 10**9 - w1)
    items = [(w1, draw(st.integers(1, 10**7)))]
    small_v = draw(st.booleans())
    for _ in range(n - 1):
        w = w1 + draw(st.integers(0, maxoff))
        v = draw(st.integers(1, 20)) if small_v else draw(st.integers(1, 10**7))
        items.append((w, v))
    total = sum(w for w, _ in items)
    mode = draw(st.integers(0, 3))
    if mode == 0:
        W = max(1, min(10**9, total * draw(st.integers(1, 9)) // 10 + draw(st.integers(-3, 3))))
    elif mode == 1:
        W = draw(st.integers(1, min(10**9, w1)))
    elif mode == 2:
        W = min(10**9, total + draw(st.integers(0, 5)))
    else:
        W = draw(st.integers(1, 10**9))
    W = max(1, min(10**9, W))
    lines = ["%d %d" % (n, W)] + ["%d %d" % it for it in items]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
