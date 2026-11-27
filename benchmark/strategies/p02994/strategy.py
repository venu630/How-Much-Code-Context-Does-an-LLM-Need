# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5 2\n",
    "3 -1\n",
    "30 -50\n",
    "2 -100\n",
    "200 100\n",
    "200 -100\n",
    "2 0\n",
    "2 -1\n",
    "101 -100\n",
    "150 -150\n" if False else "150 -149\n" if False else "150 -99\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        n = draw(st.integers(2, 200))
        l = draw(st.integers(-100, 100))
    elif mode == 1:
        n = draw(st.integers(2, 6))
        l = draw(st.integers(-8, 8))
    elif mode == 2:
        # L range straddles zero
        n = draw(st.integers(2, 200))
        lo = max(-100, -(n - 1))
        l = draw(st.integers(lo, 0))
    else:
        n = draw(st.sampled_from([2, 3, 199, 200]))
        l = draw(st.sampled_from([-100, -99, -1, 0, 1, 99, 100]))
    return "%d %d\n" % (n, l)


def inputs():
    return _gen()
