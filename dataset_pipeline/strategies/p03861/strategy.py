# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = 10**18

EXAMPLES = [
    "4 8 2\n",
    "0 5 1\n",
    "9 9 2\n",
    "1 1000000000000000000 3\n",
    "0 0 1\n",
    "0 0 1000000000000000000\n",
    "0 1000000000000000000 1\n",
    "1000000000000000000 1000000000000000000 1000000000000000000\n",
    "0 1000000000000000000 1000000000000000000\n",
    "7 13 5\n",
]


@st.composite
def _gen(draw):
    kind = draw(st.integers(0, 2))
    if kind == 0:
        a = draw(st.integers(0, 100))
        b = draw(st.integers(a, 200))
        x = draw(st.integers(1, 50))
    elif kind == 1:
        a = draw(st.integers(0, MAXV))
        b = draw(st.integers(a, MAXV))
        x = draw(st.integers(1, MAXV))
    else:
        a = draw(st.sampled_from([0, 1, MAXV - 1, MAXV]))
        b = draw(st.sampled_from([a, MAXV, min(MAXV, a + 1)]))
        if b < a:
            b = a
        x = draw(st.sampled_from([1, 2, 3, MAXV, MAXV - 1]))
    return f"{a} {b} {x}\n"


def inputs():
    return _gen()
