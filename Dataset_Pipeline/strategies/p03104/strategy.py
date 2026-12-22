from hypothesis import strategies as st

MAXV = 10**12

EXAMPLES = [
    "2 4\n",
    "123 456\n",
    "0 0\n",
    "0 1\n",
    "1 1\n",
    "0 1000000000000\n",
    "1000000000000 1000000000000\n",
    "5 5\n",
    "3 6\n",
    "999999999997 1000000000000\n",
]


@st.composite
def _pair(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        hi = 20
    elif mode == 1:
        hi = 1000
    else:
        hi = MAXV
    if mode == 3:
        # close pair near arbitrary point, controlling residues mod 4
        a = draw(st.integers(0, MAXV))
        d = draw(st.integers(0, 10))
        b = min(MAXV, a + d)
    else:
        x = draw(st.integers(0, hi))
        y = draw(st.integers(0, hi))
        a, b = min(x, y), max(x, y)
    return "%d %d\n" % (a, b)


def inputs():
    return _pair()
