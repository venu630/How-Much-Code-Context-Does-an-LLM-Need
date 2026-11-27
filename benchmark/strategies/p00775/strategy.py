# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 3\n-2 -1 3\n0 1 3\n2 3 3\n2 2\n-2 0 4\n0 2 3\n2 6\n-3 3 1\n-2 3 2\n-1 3 3\n0 3 4\n1 3 5\n2 3 6\n2 6\n-3 3 1\n-3 2 2\n-3 1 3\n-3 0 4\n-3 -1 5\n-3 -2 6\n0 0\n",
    "1 0\n0 0\n",
    "20 1\n-20 20 20\n0 0\n",
    "1 1\n-1 1 1\n0 0\n",
    "20 0\n5 2\n-5 0 1\n0 5 20\n0 0\n",
    "3 20\n" + "".join("-20 20 %d\n" % (i % 20 + 1) for i in range(20)) + "0 0\n",
    "1 2\n-20 -19 5\n19 20 5\n10 3\n-10 -9 1\n-9 10 20\n-20 20 1\n0 0\n",
]


@st.composite
def _building(draw, r):
    if draw(st.booleans()):
        lo, hi = max(-20, -r - 2), min(20, r + 2)
    else:
        lo, hi = -20, 20
    xl = draw(st.integers(lo, hi - 1))
    xr = draw(st.integers(xl + 1, hi))
    h = draw(st.integers(1, 20))
    return "%d %d %d\n" % (xl, xr, h)


@st.composite
def _dataset(draw):
    r = draw(st.integers(1, 20))
    n = draw(st.integers(0, 20))
    lines = ["%d %d\n" % (r, n)]
    for _ in range(n):
        lines.append(draw(_building(r)))
    return "".join(lines)


@st.composite
def _input(draw):
    ds = draw(st.lists(_dataset(), min_size=1, max_size=6))
    return "".join(ds) + "0 0\n"


def inputs():
    return _input()
