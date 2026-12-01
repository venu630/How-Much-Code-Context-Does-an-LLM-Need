# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = 10**18

EXAMPLES = [
    "8 3 4\n",
    "8 0 4\n",
    "6 2 4\n",
    "1 1 0\n",
    "1 0 1\n",
    "1000000000000000000 1000000000000000000 0\n",
    "1000000000000000000 1 999999999999999999\n",
    "1000000000000000000 500000000000000000 500000000000000000\n",
    "7 3 1\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 2))
    if mode == 0:
        hi = 20
    elif mode == 1:
        hi = 10**6
    else:
        hi = MAXV
    n = draw(st.integers(1, hi))
    s = draw(st.integers(1, hi))
    a = draw(st.one_of(st.just(0), st.just(s), st.integers(0, s)))
    b = s - a
    return f"{n} {a} {b}\n"


def inputs():
    return _gen()
