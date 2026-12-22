# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXT = 2 * 10**9

EXAMPLES = [
    "2 1 1 3\n",
    "1 2 3 4\n",
    "2000000000 0 0 2000000000\n",
    "0 0 1 1\n",
    "0 1 0 1\n",
    "1 0 0 1\n",
    "0 0 2000000000 2000000000\n",
    "666666667 666666667 666666666 2000000000\n",
    "5 5 5 10\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 2))
    if mode == 0:
        hi = 10
    elif mode == 1:
        hi = 1000
    else:
        hi = MAXT
    a = draw(st.integers(0, hi))
    b = draw(st.integers(0, max(0, min(hi, MAXT - a))))
    c = draw(st.integers(0, max(0, min(hi, MAXT - a - b))))
    if a + b + c == 0:
        which = draw(st.integers(0, 2))
        if which == 0:
            a = 1
        elif which == 1:
            b = 1
        else:
            c = 1
    tot = a + b + c
    kind = draw(st.integers(0, 3))
    if kind == 0 and a >= 1:
        k = draw(st.integers(1, a))
    elif kind == 1 and b >= 1:
        k = draw(st.integers(a + 1, a + b))
    elif kind == 2 and c >= 1:
        k = draw(st.integers(a + b + 1, tot))
    else:
        k = draw(st.integers(1, tot))
    return f"{a} {b} {c} {k}\n"


def inputs():
    return _gen()
