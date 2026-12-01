import itertools
import string
import math
from hypothesis import strategies as st

EXAMPLES = [
    "2 1 3 0\nAB\nAC\n",
    "3 1 0 0\nAB\nBC\nAB\n",
    "1 0 9 0\nAC\n",
    "8 6 9 1\nAC\nBC\nAB\nBC\nAC\nBC\nAB\nAB\n",
    "1 1 1 0\nAB\n",
    "2 1 1 0\nAB\nAC\n",
    "2 1 1 0\nAB\nBC\n",
    "4 1 1 1\nAB\nAB\nAC\nBC\n",
    "3 1 1 0\nAB\nAB\nAB\n",
    "200 1000000000 1000000000 0\n" + "".join(["AB\n", "AC\n", "BC\n", "AB\n"][i % 4] for i in range(200)),
]

OPTS = ["AB", "AC", "BC", "AB"]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 9))
    n = draw(st.integers(1, 200) if mode < 7 else st.integers(1, 8))
    small = st.integers(0, 3)
    if mode < 3:
        a, b = 1, 1
        c = draw(small)
    elif mode < 8:
        a = draw(small)
        b = draw(small)
        c = draw(small)
    else:
        big = st.integers(0, 10**9)
        a = draw(big)
        b = draw(big)
        c = draw(big)
    s = draw(st.lists(st.sampled_from(OPTS), min_size=n, max_size=n))
    if mode < 3:
        s[0] = "AB"
    lines = ["%d %d %d %d" % (n, a, b, c)] + s
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
