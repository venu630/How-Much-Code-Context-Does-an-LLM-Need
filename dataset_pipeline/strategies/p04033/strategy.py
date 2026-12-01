# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1 3\n",
    "-3 -1\n",
    "-1 1\n",
    "0 0\n",
    "-1000000000 1000000000\n",
    "-1000000000 -1000000000\n",
    "1000000000 1000000000\n",
    "-1000000000 -999999999\n",
    "-5 -5\n",
    "0 10\n",
]


@st.composite
def _pair(draw):
    kind = draw(st.integers(0, 5))
    if kind == 0:
        a = draw(st.integers(-10, 10))
        b = draw(st.integers(a, 10))
    elif kind == 1:
        a = draw(st.integers(-10**9, -1))
        b = draw(st.integers(a, -1))
    elif kind == 2:
        a = draw(st.integers(1, 10**9))
        b = draw(st.integers(a, 10**9))
    elif kind == 3:
        a = draw(st.integers(-10**9, 0))
        b = draw(st.integers(0, 10**9))
    elif kind == 4:
        x = draw(st.integers(-10**9, 10**9))
        y = draw(st.integers(-10**9, 10**9))
        a, b = min(x, y), max(x, y)
    else:
        a = draw(st.sampled_from([-10**9, -10**9 + 1, -1, 0, 1, 10**9 - 1, 10**9]))
        d = draw(st.integers(0, 3))
        b = min(a + d, 10**9)
    return f"{a} {b}\n"


def inputs():
    return _pair()
