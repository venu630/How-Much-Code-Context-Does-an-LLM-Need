# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 8 2\n",
    "4 8 3\n",
    "2 9 100\n",
    "1 1 1\n",
    "1 1 100\n",
    "1000000000 1000000000 1\n",
    "999999000 1000000000 100\n",
    "5 204 100\n",
    "5 205 100\n",
    "10 11 1\n",
]


@st.composite
def _gen(draw):
    k = draw(st.integers(min_value=1, max_value=100))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        span = draw(st.integers(min_value=0, max_value=10))
    elif mode == 1:
        span = draw(st.integers(min_value=max(0, 2 * k - 3), max_value=2 * k + 2))
    else:
        span = draw(st.integers(min_value=0, max_value=1000))
    a_mode = draw(st.integers(min_value=0, max_value=2))
    if a_mode == 0:
        a = draw(st.integers(min_value=1, max_value=100))
    elif a_mode == 1:
        a = 10**9 - span
    else:
        a = draw(st.integers(min_value=1, max_value=10**9 - span))
    b = a + span
    return f"{a} {b} {k}\n"


def inputs():
    return _gen()
