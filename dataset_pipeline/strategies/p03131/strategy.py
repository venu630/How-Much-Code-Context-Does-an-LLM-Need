# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 2 6\n",
    "7 3 4\n",
    "314159265 35897932 384626433\n",
    "1 1 1\n",
    "1000000000 1000000000 1000000000\n",
    "1000000000 1 1000000000\n",
    "5 10 20\n",
    "10 2 4\n",
    "10 2 5\n",
    "1000000000 999999999 1\n",
]


@st.composite
def _gen(draw):
    small = st.integers(min_value=1, max_value=20)
    big = st.integers(min_value=1, max_value=10**9)
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        k, a, b = draw(small), draw(small), draw(small)
    elif mode == 1:
        k, a, b = draw(big), draw(big), draw(big)
    elif mode == 2:
        a = draw(st.integers(min_value=1, max_value=10**9 - 5))
        b = a + draw(st.integers(min_value=-min(a - 1, 3), max_value=4))
        k = draw(big)
    else:
        a = draw(st.integers(min_value=1, max_value=1000))
        k = max(1, a + draw(st.integers(min_value=-5, max_value=5)))
        b = draw(big)
    return f"{k} {a} {b}\n"


def inputs():
    return _gen()
