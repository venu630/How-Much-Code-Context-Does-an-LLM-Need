import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "3\n1 2\n3 4\n5 6\n",
    "3\n1010 10\n1000 1\n20 1020\n",
    "2\n1 1\n1000000000 1000000000\n",
    "1\n5 5\n",
    "1\n1 1000000000\n",
    "4\n7 7\n7 7\n7 7\n7 7\n",
    "5\n1 100\n50 60\n40 70\n2 3\n99 98\n",
    "200\n" + "".join("%d %d\n" % ((i * 7919) % 1000000000 + 1, (i * 104729) % 1000000000 + 1) for i in range(200)),
    "3\n1000000000 1\n1 1000000000\n500000000 500000000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 30), st.integers(1, 200)))
    mode = draw(st.sampled_from(["small", "mid", "full"]))
    if mode == "small":
        hi = draw(st.integers(1, 10))
    elif mode == "mid":
        hi = draw(st.integers(10, 1000))
    else:
        hi = 10**9
    v = st.integers(1, hi)
    lines = []
    for _ in range(n):
        x = draw(v)
        y = draw(v)
        lines.append("%d %d" % (x, y))
    return str(n) + "\n" + "\n".join(lines) + "\n"


def inputs():
    return _gen()
