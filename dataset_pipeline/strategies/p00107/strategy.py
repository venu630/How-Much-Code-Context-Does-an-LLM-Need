import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "10 6 8\n5\n4\n8\n6\n2\n5\n0 0 0\n",
    "1 1 1\n1\n1\n0 0 0\n",
    "6 8 100\n3\n5\n6\n4\n0 0 0\n",
    "3 4 5\n4\n2\n3\n1\n100\n5 12 13\n3\n6\n7\n1\n0 0 0\n",
    "1000 1000 1000\n3\n707\n708\n1000\n0 0 0\n",
    "2 2 2\n2\n1\n2\n7 24 25\n2\n12\n13\n9 40 41\n3\n20\n21\n1\n0 0 0\n",
    "5 5 5\n6\n3\n4\n3\n4\n1\n10\n0 0 0\n",
]


def _rm(a, b, c):
    return min(math.sqrt(a * a + b * b), math.sqrt(b * b + c * c), math.sqrt(c * c + a * a)) / 2


@st.composite
def _dataset(draw, max_holes):
    kind = draw(st.integers(0, 3))
    if kind == 0:
        # Pythagorean-ish to hit exact equality boundary
        m = draw(st.integers(2, 20))
        k = draw(st.integers(1, m - 1))
        mult = draw(st.integers(1, 3))
        a = (m * m - k * k) * mult
        b = 2 * m * k * mult
        c = draw(st.integers(max(a, b), max(a, b) + 200))
        dims = [a, b, c]
        perm = draw(st.permutations(dims))
        a, b, c = perm
    elif kind == 1:
        a = draw(st.integers(1, 10))
        b = draw(st.integers(1, 10))
        c = draw(st.integers(1, 10))
    else:
        a = draw(st.integers(1, 1000))
        b = draw(st.integers(1, 1000))
        c = draw(st.integers(1, 1000))
    rm = _rm(a, b, c)
    base = int(math.floor(rm))
    n = draw(st.integers(1, max_holes))
    near = st.integers(max(1, base - 2), base + 2)
    anyr = st.integers(1, max(2, 2 * base + 5))
    rs = draw(st.lists(st.one_of(near, near, anyr), min_size=n, max_size=n))
    lines = ["%d %d %d" % (a, b, c), str(n)] + [str(r) for r in rs]
    return lines


@st.composite
def _input(draw):
    k = draw(st.integers(1, 4))
    out = []
    for _ in range(k):
        out.extend(draw(_dataset(50)))
    out.append("0 0 0")
    return "\n".join(out) + "\n"


def inputs():
    return _input()
