# MASK_UNREACHABLE
import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, m, c, b, a):
    lines = [f"{n} {m} {c}", " ".join(map(str, b))]
    for row in a:
        lines.append(" ".join(map(str, row)))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "2 3 -10\n1 2 3\n3 2 1\n1 2 2\n",
    "5 2 -4\n-2 5\n100 41\n100 40\n-3 0\n-6 -2\n18 -13\n",
    "3 3 0\n100 -100 0\n0 100 100\n100 100 100\n-100 100 100\n",
    "1 1 0\n0\n0\n",
    "1 1 1\n0\n0\n",
    "1 1 -100\n100\n100\n",
    _fmt(20, 20, 100, [100] * 20, [[100] * 20 for _ in range(20)]),
    _fmt(20, 20, -100, [-100] * 20, [[100] * 20 for _ in range(20)]),
    _fmt(20, 20, 0, [(-1) ** j * 100 for j in range(20)],
         [[(-1) ** (i + j) * 100 for j in range(20)] for i in range(20)]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 20))
    m = draw(st.integers(1, 20))
    small = draw(st.booleans())
    val = st.integers(-3, 3) if small else st.integers(-100, 100)
    c = draw(st.integers(-100, 100))
    b = draw(st.lists(val, min_size=m, max_size=m))
    a = draw(st.lists(st.lists(val, min_size=m, max_size=m), min_size=n, max_size=n))
    return _fmt(n, m, c, b, a)


def inputs():
    return _gen()
