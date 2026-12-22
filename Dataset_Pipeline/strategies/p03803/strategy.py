# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "8 6\n",
    "1 1\n",
    "13 1\n",
    "1 13\n",
    "2 13\n",
    "13 2\n",
    "1 2\n",
    "2 1\n",
    "7 7\n",
    "13 13\n",
]


@st.composite
def _pair(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        a = draw(st.integers(1, 13))
        b = draw(st.integers(1, 13))
    elif mode == 1:
        a = draw(st.integers(1, 13))
        b = a
    elif mode == 2:
        a = 1
        b = draw(st.integers(1, 13))
        if draw(st.booleans()):
            a, b = b, a
    else:
        a = draw(st.integers(2, 13))
        b = draw(st.integers(2, 13))
    return "%d %d\n" % (a, b)


def inputs():
    return _pair()
