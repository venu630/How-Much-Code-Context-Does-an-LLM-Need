from hypothesis import strategies as st

EXAMPLES = [
    "0 0 0 1\n",
    "2 3 6 6\n",
    "31 -41 -59 26\n",
    "0 1 0 0\n",
    "5 5 -5 5\n",
    "-5 5 5 5\n",
    "100 100 -100 -100\n",
    "-100 -100 100 100\n",
    "100 -100 100 100\n",
    "0 0 1 0\n",
]


@st.composite
def _gen(draw):
    v = st.integers(-100, 100)
    small = st.integers(-3, 3)
    mode = draw(st.integers(0, 3))
    if mode == 0:
        # same x: vertical segment
        x1 = draw(v)
        x2 = x1
        y1 = draw(v)
        y2 = draw(v.filter(lambda t: t != y1))
    elif mode == 1:
        # same y: horizontal segment
        y1 = draw(v)
        y2 = y1
        x1 = draw(v)
        x2 = draw(v.filter(lambda t: t != x1))
    elif mode == 2:
        # small values, anywhere
        x1, y1, x2, y2 = draw(small), draw(small), draw(small), draw(small)
        if (x1, y1) == (x2, y2):
            x2 = x1 + 1
    else:
        # fully random
        x1, y1, x2, y2 = draw(v), draw(v), draw(v), draw(v)
        if (x1, y1) == (x2, y2):
            if x2 < 100:
                x2 += 1
            else:
                x2 -= 1
    return f"{x1} {y1} {x2} {y2}\n"


def inputs():
    return _gen()
