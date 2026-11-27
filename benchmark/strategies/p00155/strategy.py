# MASK_UNREACHABLE
import math
import string
import itertools
from hypothesis import strategies as st

SAMPLE = """4
1 0 0
2 30 0
3 60 40
4 0 60
2
1 3
1 4
22
1 0 0
2 150 40
3 30 20
4 180 150
5 40 80
6 130 130
7 72 28
8 172 118
9 50 50
10 160 82
11 90 105
12 144 131
13 130 64
14 80 140
15 38 117
16 190 90
17 60 100
18 100 70
19 130 100
20 71 69
21 200 110
22 120 150
1
1 22
0
"""


def _big_example():
    lines = ["100"]
    for i in range(1, 101):
        lines.append("%d %d %d" % (i, (i - 1) * 40 - 1000 if (i - 1) * 40 - 1000 <= 1000 else 1000, 0))
    lines.append("100")
    for i in range(1, 101):
        lines.append("%d %d" % (1, i))
    lines.append("0")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    SAMPLE,
    "1\n1 0 0\n1\n1 1\n0\n",
    "2\n1 0 0\n2 50 0\n1\n1 2\n0\n",
    "2\n2 -1000 -1000\n1 1000 1000\n2\n1 2\n2 1\n0\n",
    "3\n3 0 0\n1 30 40\n2 60 80\n3\n3 2\n2 3\n1 1\n0\n",
    "3\n1 0 0\n2 51 0\n3 0 51\n1\n1 3\n2\n1 0 0\n2 0 50\n1\n2 1\n0\n",
    _big_example(),
]


@st.composite
def _dataset(draw):
    n = draw(st.integers(1, 30))
    perm = draw(st.permutations(list(range(1, n + 1))))
    spread = draw(st.sampled_from([60, 150, 400, 1000]))
    cx = draw(st.integers(-1000 + spread, 1000 - spread)) if spread < 1000 else 0
    cy = draw(st.integers(-1000 + spread, 1000 - spread)) if spread < 1000 else 0
    lines = [str(n)]
    for b in perm:
        x = draw(st.integers(max(-1000, cx - spread), min(1000, cx + spread)))
        y = draw(st.integers(max(-1000, cy - spread), min(1000, cy + spread)))
        lines.append("%d %d %d" % (b, x, y))
    m = draw(st.integers(1, 20))
    lines.append(str(m))
    for _ in range(m):
        s = draw(st.integers(1, n))
        g = draw(st.one_of(st.integers(1, n), st.just(s)))
        lines.append("%d %d" % (s, g))
    return "\n".join(lines)


@st.composite
def _full(draw):
    k = draw(st.integers(1, 4))
    parts = [draw(_dataset()) for _ in range(k)]
    return "\n".join(parts) + "\n0\n"


def inputs():
    return _full()
