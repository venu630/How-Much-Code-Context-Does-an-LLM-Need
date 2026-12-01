# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1 2 3 4\n",
    "13 1 4 3000\n",
    "1 1 1 1\n",
    "3000 3000 3000 3000\n",
    "3000 3000 3000 1\n",
    "7 11 13 3000\n",
    "2 2 2 2999\n",
    "1 1 1 1000\n",
    "5 5 1 3000\n",
]


def _cost(r, g, n):
    return (n // r + 1) * (n // g + 1) // 2 + n // r


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        r = draw(st.integers(1, 3000))
        g = draw(st.integers(1, 3000))
        b = draw(st.integers(1, 3000))
        n = draw(st.integers(1, 50))
    elif mode == 1:
        r = draw(st.integers(1000, 3000))
        g = draw(st.integers(1000, 3000))
        b = draw(st.integers(1000, 3000))
        n = draw(st.integers(1, 3000))
    elif mode == 2:
        r = draw(st.integers(1, 20))
        g = draw(st.integers(1, 20))
        b = draw(st.integers(1, 20))
        n = draw(st.integers(1, 3000))
    else:
        r = draw(st.integers(1, 3000))
        g = draw(st.integers(1, 3000))
        b = draw(st.integers(1, 3000))
        n = draw(st.integers(1, 3000))
    while n > 1 and _cost(r, g, n) > 1200000:
        n = n // 2
    return "%d %d %d %d\n" % (r, g, b, n)


def inputs():
    return _gen()
