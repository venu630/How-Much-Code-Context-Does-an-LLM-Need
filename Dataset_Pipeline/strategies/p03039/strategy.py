# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 2 2\n",
    "4 5 4\n",
    "100 100 5000\n",
    "1 2 2\n",
    "2 1 2\n",
    "1 200000 200000\n",
    "200000 1 2\n",
    "400 500 123456\n",
    "3 3 9\n",
]


@st.composite
def _gen(draw):
    big = draw(st.booleans())
    limit = 200000 if big and draw(st.integers(0, 4)) == 0 else 2000
    n = draw(st.integers(1, limit))
    mmax = limit // n
    if n == 1:
        m = draw(st.integers(2, max(2, mmax)))
    else:
        m = draw(st.integers(1, max(1, mmax)))
    tot = n * m
    k = draw(st.one_of(st.just(2), st.just(tot), st.integers(2, tot)))
    return f"{n} {m} {k}\n"


def inputs():
    return _gen()
