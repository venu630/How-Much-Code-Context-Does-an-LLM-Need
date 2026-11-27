# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 20\n",
    "25 100\n",
    "314159265 358979323846264338\n",
    "1 1\n",
    "1 1000000000000000000\n",
    "1000000000000000000 1000000000000000000\n",
    "5 9\n",
    "5 10\n",
    "1 2\n",
    "576460752303423488 1000000000000000000\n",
]

MAXV = 10 ** 18


@st.composite
def _pair(draw):
    mode = draw(st.integers(0, 4))
    if mode == 0:
        # small values
        x = draw(st.integers(1, 100))
        y = draw(st.integers(x, 1000))
    elif mode == 1:
        # anywhere in the full range
        x = draw(st.integers(1, MAXV))
        y = draw(st.integers(x, MAXV))
    elif mode == 2:
        # y exactly at (or one off) x * 2^k
        x = draw(st.integers(1, 10 ** 9))
        k = draw(st.integers(0, 29))
        delta = draw(st.integers(-1, 1))
        y = min(MAXV, max(x, x * (2 ** k) + delta))
    elif mode == 3:
        # x == y
        x = draw(st.integers(1, MAXV))
        y = x
    else:
        # powers of two
        a = draw(st.integers(0, 59))
        b = draw(st.integers(a, 59))
        x = min(MAXV, 2 ** a)
        y = min(MAXV, max(x, 2 ** b))
    return f"{x} {y}\n"


def inputs():
    return _pair()
