# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "7\n500 600\n",
    "4\n5 7\n",
    "1\n11 11\n",
    "1000\n1 1000\n",
    "1000\n1 999\n",
    "1\n1 1\n",
    "1000\n1000 1000\n",
    "999\n1 998\n",
    "2\n3 3\n",
    "500\n501 999\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        k = draw(st.integers(1, 1000))
        a = draw(st.integers(1, 1000))
        b = draw(st.integers(a, 1000))
    elif mode == 1:
        k = draw(st.integers(1, 50))
        a = draw(st.integers(1, 1000))
        b = draw(st.integers(a, min(1000, a + k)))
    elif mode == 2:
        k = draw(st.integers(2, 1000))
        m = draw(st.integers(0, (1000 - 1) // k))
        lo = m * k + 1
        hi = min(1000, (m + 1) * k - 1)
        if lo > hi:
            lo, hi = 1, 1
            k = 2
        a = draw(st.integers(lo, hi))
        b = draw(st.integers(a, hi))
    else:
        k = draw(st.integers(1, 1000))
        mult = k * draw(st.integers(1, 1000 // k))
        if draw(st.booleans()):
            a = mult
            b = draw(st.integers(a, 1000))
        else:
            b = mult
            a = draw(st.integers(1, b))
    return "%d\n%d %d\n" % (k, a, b)


def inputs():
    return _gen()
