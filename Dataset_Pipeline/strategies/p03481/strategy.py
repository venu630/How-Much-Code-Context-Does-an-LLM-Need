# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = 10**18

EXAMPLES = [
    "3 20\n",
    "25 100\n",
    "314159265 358979323846264338\n",
    "1 1\n",
    "1 1000000000000000000\n",
    "1000000000000000000 1000000000000000000\n",
    "1 2\n",
    "5 9\n",
    "1 576460752303423488\n",
    "500000000000000000 1000000000000000000\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 4))
    if mode == 0:
        a = draw(st.integers(1, MAXV))
        b = draw(st.integers(1, MAXV))
        x, y = min(a, b), max(a, b)
    elif mode == 1:
        x = draw(st.integers(1, MAXV))
        y = x
    elif mode == 2:
        x = draw(st.integers(1, 10**6))
        k = draw(st.integers(0, 40))
        y = x * (2 ** k)
        d = draw(st.sampled_from([0, -1, 1]))
        y = y + d
        y = max(x, min(MAXV, y))
    elif mode == 3:
        x = draw(st.integers(1, 100))
        y = draw(st.integers(x, 1000))
    else:
        x = draw(st.integers(1, MAXV))
        y = draw(st.integers(x, MAXV))
    return f"{x} {y}\n"


def inputs():
    return _gen()
