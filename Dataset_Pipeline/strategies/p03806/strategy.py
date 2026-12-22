# MASK_UNREACHABLE
import math
from hypothesis import strategies as st

def _fmt(n, ma, mb, rows):
    s = f"{n} {ma} {mb}\n"
    for a, b, c in rows:
        s += f"{a} {b} {c}\n"
    return s

EXAMPLES = [
    "3 1 1\n1 2 1\n2 1 2\n3 3 10\n",
    "1 1 10\n10 10 10\n",
    "1 1 1\n1 1 1\n",
    _fmt(40, 1, 1, [(10, 10, 100)] * 40),
    _fmt(40, 3, 7, [((i % 10) + 1, ((i * 3) % 10) + 1, (i * 7) % 100 + 1) for i in range(40)]),
    _fmt(5, 10, 1, [(1, 10, 5)] * 5),
    _fmt(2, 2, 3, [(2, 3, 50), (4, 6, 1)]),
    _fmt(10, 9, 10, [(9, 10, 100), (1, 1, 1), (8, 9, 3), (10, 10, 2), (1, 2, 7), (5, 5, 5), (3, 4, 9), (6, 7, 1), (2, 1, 4), (10, 9, 6)]),
]

@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 15), st.integers(1, 40)))
    pairs = [(x, y) for x in range(1, 11) for y in range(1, 11) if math.gcd(x, y) == 1]
    ma, mb = draw(st.sampled_from(pairs))
    rows = []
    for _ in range(n):
        a = draw(st.integers(1, 10))
        b = draw(st.integers(1, 10))
        c = draw(st.integers(1, 100))
        rows.append((a, b, c))
    return _fmt(n, ma, mb, rows)

def inputs():
    return _gen()
