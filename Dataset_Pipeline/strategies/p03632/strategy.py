# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "0 75 25 100\n",
    "0 33 66 99\n",
    "10 90 20 80\n",
    "0 1 0 1\n",
    "0 100 0 100\n",
    "99 100 0 1\n",
    "0 50 50 100\n",
    "5 6 0 100\n",
    "20 30 25 26\n",
]


@st.composite
def _interval(draw):
    mode = draw(st.integers(0, 2))
    if mode == 0:
        x = draw(st.integers(0, 99))
        y = draw(st.integers(x + 1, 100))
    elif mode == 1:
        x = draw(st.sampled_from([0, 1, 50, 98, 99]))
        y = draw(st.sampled_from([v for v in [1, 2, 50, 51, 99, 100] if v > x]))
    else:
        x = draw(st.integers(0, 99))
        y = x + 1
    return x, y


@st.composite
def _gen(draw):
    a, b = draw(_interval())
    c, d = draw(_interval())
    return f"{a} {b} {c} {d}\n"


def inputs():
    return _gen()
