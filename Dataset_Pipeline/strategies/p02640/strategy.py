# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 8\n",
    "2 100\n",
    "1 2\n",
    "1 1\n",
    "100 100\n",
    "50 100\n",
    "25 100\n",
    "1 4\n",
    "100 1\n",
    "1 6\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 1))
    if mode == 0:
        x = draw(st.integers(1, 100))
        y = draw(st.integers(1, 100))
    else:
        x = draw(st.integers(1, 50))
        lo = 2 * x
        hi = min(100, 4 * x)
        if lo % 2:
            lo += 1
        y = draw(st.integers(lo // 2, hi // 2)) * 2
    return f"{x} {y}\n"


def inputs():
    return _gen()
