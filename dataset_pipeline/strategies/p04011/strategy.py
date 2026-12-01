# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5\n3\n10000\n9000\n",
    "2\n3\n10000\n9000\n",
    "1\n1\n2\n1\n",
    "10000\n10000\n10000\n9999\n",
    "10000\n1\n10000\n1\n",
    "1\n10000\n10000\n1\n",
    "3\n3\n5\n4\n",
    "4\n3\n5\n4\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        k = draw(st.integers(1, 10000))
        n = draw(st.integers(1, k))
    elif mode == 1:
        n = draw(st.integers(2, 10000))
        k = draw(st.integers(1, n - 1))
    elif mode == 2:
        k = draw(st.integers(1, 9999))
        n = k + draw(st.integers(0, 1))
    else:
        n = draw(st.integers(1, 10000))
        k = draw(st.integers(1, 10000))
    x = draw(st.integers(2, 10000))
    y = draw(st.integers(1, x - 1))
    return f"{n}\n{k}\n{x}\n{y}\n"


def inputs():
    return _gen()
