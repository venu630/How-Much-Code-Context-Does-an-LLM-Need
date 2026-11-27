# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2\n2\n2\n100\n",
    "5\n1\n0\n150\n",
    "30\n40\n50\n6000\n",
    "1\n0\n0\n50\n",
    "0\n0\n1\n50\n",
    "50\n50\n50\n20000\n",
    "50\n50\n50\n10000\n",
    "0\n50\n0\n5000\n",
    "50\n0\n0\n500\n",
]


@st.composite
def _gen(draw):
    a = draw(st.integers(0, 50))
    b = draw(st.integers(0, 50))
    c = draw(st.integers(0, 50))
    if a + b + c == 0:
        which = draw(st.integers(0, 2))
        if which == 0:
            a = 1
        elif which == 1:
            b = 1
        else:
            c = 1
    mode = draw(st.integers(0, 2))
    if mode == 0:
        k = draw(st.integers(1, 400))
        x = 50 * k
    else:
        i = draw(st.integers(0, a))
        j = draw(st.integers(0, b))
        k = draw(st.integers(0, c))
        tot = 500 * i + 100 * j + 50 * k
        if tot < 50:
            tot = 50
        if tot > 20000:
            tot = 20000
        x = tot
    return f"{a}\n{b}\n{c}\n{x}\n"


def inputs():
    return _gen()
