# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5 2 4\n",
    "5 2 3\n",
    "2 1 2\n",
    "3 1 3\n",
    "1000000000000000000 1 1000000000000000000\n",
    "1000000000000000000 1 2\n",
    "1000000000000000000 999999999999999999 1000000000000000000\n",
    "1000000000000000000 123456789012345 987654321098765432\n",
    "10 4 7\n",
]


@st.composite
def _case(draw):
    big = draw(st.booleans())
    if big:
        n = draw(st.integers(min_value=2, max_value=10**18))
    else:
        n = draw(st.integers(min_value=2, max_value=50))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        a = 1
        b = draw(st.integers(min_value=2, max_value=n))
    elif mode == 1:
        b = n
        a = draw(st.integers(min_value=1, max_value=n - 1))
    elif mode == 2:
        a = draw(st.integers(min_value=1, max_value=n - 1))
        b = a + 1
    else:
        a = draw(st.integers(min_value=1, max_value=n - 1))
        b = draw(st.integers(min_value=a + 1, max_value=n))
    return f"{n} {a} {b}\n"


def inputs():
    return _case()
