# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 5 4\n",
    "2 2 6\n",
    "5 3 2\n",
    "1 1 1\n",
    "1 1 2\n",
    "100 100 200\n",
    "100 100 99\n",
    "100 1 102\n",
    "50 50 50\n",
    "1 100 101\n",
]


@st.composite
def _gen(draw):
    a = draw(st.integers(1, 100))
    b = draw(st.integers(1, 100))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        x = draw(st.integers(1, 200))
    elif mode == 1:
        x = draw(st.integers(a, a + b))
    else:
        x = draw(st.sampled_from([a - 1, a, a + b, a + b + 1]))
        x = max(1, min(200, x))
    return f"{a} {b} {x}\n"


def inputs():
    return _gen()
