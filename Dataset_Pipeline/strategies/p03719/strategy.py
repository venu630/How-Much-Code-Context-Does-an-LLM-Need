# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1 3 2\n",
    "6 5 4\n",
    "2 2 2\n",
    "-100 100 0\n",
    "-100 -100 -100\n",
    "100 100 100\n",
    "100 -100 0\n",
    "-100 100 -100\n",
    "-100 100 100\n",
    "0 5 6\n",
]


@st.composite
def _gen(draw):
    v = st.integers(-100, 100)
    a = draw(v)
    b = draw(v)
    mode = draw(st.integers(0, 3))
    if mode == 0 and a <= b:
        c = draw(st.integers(a, b))
    elif mode == 1:
        c = draw(st.sampled_from([a, b, a - 1 if a > -100 else a, b + 1 if b < 100 else b]))
    else:
        c = draw(v)
    return f"{a} {b} {c}\n"


def inputs():
    return _gen()
