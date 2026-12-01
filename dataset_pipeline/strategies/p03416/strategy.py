# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "11009 11332\n",
    "31415 92653\n",
    "10000 99999\n",
    "10000 10000\n",
    "99999 99999\n",
    "10001 10001\n",
    "12321 12321\n",
    "10000 10002\n",
    "99998 99999\n",
]

@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 2))
    if mode == 0:
        a = draw(st.integers(10000, 99999))
        b = a
    elif mode == 1:
        a = draw(st.integers(10000, 99999))
        b = draw(st.integers(a, min(99999, a + 200)))
    else:
        x = draw(st.integers(10000, 99999))
        y = draw(st.integers(10000, 99999))
        a, b = min(x, y), max(x, y)
    return f"{a} {b}\n"

def inputs():
    return _gen()
