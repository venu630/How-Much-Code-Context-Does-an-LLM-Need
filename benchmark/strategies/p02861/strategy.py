# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n0 0\n1 0\n0 1\n",
    "2\n-879 981\n-866 890\n",
    "8\n-406 10\n512 859\n494 362\n-955 -475\n128 553\n-986 -885\n763 77\n449 310\n",
    "2\n0 0\n0 1\n",
    "2\n-1000 -1000\n1000 1000\n",
    "4\n-1000 -1000\n1000 -1000\n-1000 1000\n1000 1000\n",
    "8\n0 0\n1 0\n2 0\n3 0\n4 0\n5 0\n6 0\n7 0\n",
    "5\n1000 1000\n-1000 1000\n0 0\n999 -1000\n-1000 -999\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(2, 8))
    small = draw(st.booleans())
    lim = 3 if small else 1000
    coord = st.tuples(st.integers(-lim, lim), st.integers(-lim, lim))
    pts = draw(st.lists(coord, min_size=n, max_size=n, unique=True))
    lines = [str(n)] + [f"{x} {y}" for x, y in pts]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
