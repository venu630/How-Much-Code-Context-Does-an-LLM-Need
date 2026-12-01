import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "3 5\n0 1 2 1\n0 2 3 2\n0 3 3 3\n1 2\n1 3\n",
    "4 3\n1 2\n0 1 4 1\n1 2\n",
    "1 3\n0 1 1 1000\n1 1\n1 1\n",
    "8 4\n0 1 8 5\n0 2 7 3\n1 4\n1 8\n",
    "16 6\n0 2 15 1000\n0 1 16 0\n0 3 9 7\n1 5\n1 1\n1 16\n",
    "100000 5\n0 1 100000 1000\n0 2 99999 1\n0 50000 50001 3\n1 1\n1 50000\n",
    "7 6\n0 1 7 2\n0 3 5 4\n1 1\n1 4\n1 7\n0 2 6 1000\n",
    "2 3\n0 1 2 10\n1 1\n1 2\n",
]


@st.composite
def _gen(draw):
    big = draw(st.integers(0, 9)) == 0
    if big:
        n = draw(st.integers(1000, 100000))
    else:
        n = draw(st.integers(1, 200))
    q = draw(st.integers(1, 200))
    lines = ["%d %d" % (n, q)]
    for _ in range(q):
        kind = draw(st.integers(0, 9))
        if kind < 6:
            mode = draw(st.integers(0, 3))
            if mode == 0 and n >= 1:
                # wide range
                s = draw(st.integers(1, max(1, n // 4 + 1)))
                t = draw(st.integers(max(s, n - n // 4 - 1), n))
            elif mode == 1 and n >= 3:
                s = draw(st.integers(1, n - 2))
                t = draw(st.integers(s + 2, n))
            elif mode == 2:
                s = 1
                t = n
            else:
                s = draw(st.integers(1, n))
                t = draw(st.integers(s, n))
            x = draw(st.one_of(st.integers(0, 1000), st.sampled_from([0, 1, 1000])))
            lines.append("0 %d %d %d" % (s, t, x))
        else:
            i = draw(st.integers(1, n))
            lines.append("1 %d" % i)
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
