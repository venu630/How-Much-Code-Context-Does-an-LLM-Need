import math
import string
import itertools
from hypothesis import strategies as st

MAXN = 9

EXAMPLES = [
    "3\n1 2 300\n3 3 600\n1 4 800\n",
    "5\n3 5 400\n5 3 700\n5 5 1000\n5 7 700\n7 5 400\n",
    "6\n2 5 1000\n5 2 1100\n5 5 1700\n-2 -5 900\n-5 -2 600\n-5 -5 2200\n",
    "8\n2 2 286017\n3 1 262355\n2 -2 213815\n1 -3 224435\n-2 -2 136860\n-3 -1 239338\n-2 2 217647\n-1 3 141903\n",
    "1\n0 0 1\n",
    "1\n10000 -10000 1000000\n",
    "2\n10000 10000 1000000\n-10000 -10000 1000000\n",
    "9\n10000 10000 1000000\n-10000 10000 1000000\n10000 -10000 1000000\n-10000 -10000 1000000\n9999 1 999999\n1 9999 1\n-5000 7000 500000\n3 -3 2\n0 10000 7\n",
    "4\n1 1 5\n1 2 5\n2 1 5\n2 2 5\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=MAXN))
    mode = draw(st.sampled_from(["small", "medium", "large"]))
    if mode == "small":
        lim = max(2, math.isqrt(n) + 1)
    elif mode == "medium":
        lim = 50
    else:
        lim = 10000
    coord = st.integers(min_value=-lim, max_value=lim)
    pts = draw(st.lists(st.tuples(coord, coord), min_size=n, max_size=n, unique=True))
    pmode = draw(st.sampled_from(["small", "big", "any"]))
    if pmode == "small":
        ps = st.integers(min_value=1, max_value=10)
    elif pmode == "big":
        ps = st.integers(min_value=999000, max_value=1000000)
    else:
        ps = st.integers(min_value=1, max_value=1000000)
    lines = [str(n)]
    for (x, y) in pts:
        p = draw(ps)
        lines.append(f"{x} {y} {p}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
