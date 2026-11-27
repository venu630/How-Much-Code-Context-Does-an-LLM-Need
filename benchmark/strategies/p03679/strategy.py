# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 3 6\n",
    "6 5 1\n",
    "3 7 12\n",
    "1 1 1\n",
    "1 1 2\n",
    "1 1 3\n",
    "1000000000 1 1000000000\n",
    "1 1 1000000000\n",
    "1000000000 1000000000 1000000000\n",
    "5 10 15\n",
]

LIM = 10**9


@st.composite
def _gen(draw):
    kind = draw(st.integers(0, 4))
    if kind == 0:
        # delicious: b <= a
        a = draw(st.integers(1, LIM))
        b = draw(st.integers(1, a))
        x = draw(st.integers(1, LIM))
    elif kind == 1:
        # safe: 0 < b - a <= x
        a = draw(st.integers(1, LIM - 1))
        b = draw(st.integers(a + 1, LIM))
        x = draw(st.integers(b - a, LIM))
    elif kind == 2:
        # dangerous: b - a > x
        a = draw(st.integers(1, LIM - 2))
        b = draw(st.integers(a + 2, LIM))
        x = draw(st.integers(1, b - a - 1))
    elif kind == 3:
        # boundary: b - a in {x, x+1}, or b == a
        x = draw(st.integers(1, 100))
        a = draw(st.integers(1, 100))
        b = a + draw(st.sampled_from([0, x, x + 1]))
    else:
        x = draw(st.integers(1, 20))
        a = draw(st.integers(1, 20))
        b = draw(st.integers(1, 40))
    return f"{x} {a} {b}\n"


def inputs():
    return _gen()
