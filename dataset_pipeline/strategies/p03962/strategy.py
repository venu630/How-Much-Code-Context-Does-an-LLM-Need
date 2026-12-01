# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 1 4\n",
    "3 3 33\n",
    "1 1 1\n",
    "100 100 100\n",
    "1 100 1\n",
    "1 2 3\n",
    "100 99 100\n",
    "5 7 7\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    v = st.integers(1, 100)
    if mode == 0:
        # three independent colors (usually all different)
        a, b, c = draw(v), draw(v), draw(v)
    elif mode == 1:
        # all three the same color
        a = draw(v)
        b = c = a
    elif mode == 2:
        # exactly one pair shares a color, in any position
        x = draw(v)
        y = draw(v.filter(lambda t: t != x))
        a, b, c = draw(st.permutations([x, x, y]))
    else:
        # values near the boundaries 1 and 100
        e = st.sampled_from([1, 2, 99, 100])
        a, b, c = draw(e), draw(e), draw(e)
    return f"{a} {b} {c}\n"


def inputs():
    return _gen()
