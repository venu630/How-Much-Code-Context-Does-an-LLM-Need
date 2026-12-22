# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 2\n",
    "10 3\n",
    "1 2\n",
    "1 100\n",
    "2 100\n",
    "1000000 100\n",
    "1000000000 2\n",
    "999999937 5\n",
    "314159265 10\n",
    "100 50\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        n = draw(st.integers(1, 100))
        k = draw(st.integers(2, 100))
    elif mode == 1:
        n = draw(st.integers(1, 1000000))
        k = draw(st.integers(2, 100))
    elif mode == 2:
        n = draw(st.integers(1, 10**9))
        k = draw(st.integers(2, 10))
    else:
        n = draw(st.sampled_from([1, 2, 3, 4, 10**9, 10**9 - 1, 999999937, 10**8, 31622 * 31622]))
        k = draw(st.integers(2, 10)) if n > 10**6 else draw(st.integers(2, 100))
    return f"{n} {k}\n"


def inputs():
    return _gen()
