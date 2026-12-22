# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 8 5\n",
    "7 3 1\n",
    "10 2 4\n",
    "31 41 59\n",
    "0 100 50\n",
    "100 0 1\n",
    "0 2 1\n",
    "0 1 100\n",
    "99 100 0\n",
    "100 98 99\n",
]


@st.composite
def _gen(draw):
    vals = draw(st.lists(st.integers(0, 100), min_size=3, max_size=3, unique=True))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        a, b, c = vals
    else:
        s = sorted(vals)
        if mode == 1:
            a, c, b = s
        else:
            b, c, a = s
    return f"{a} {b} {c}\n"


def inputs():
    return _gen()
