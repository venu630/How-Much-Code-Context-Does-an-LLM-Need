# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1 1 2 2\n",
    "2 1 3 4\n",
    "31 41 59 265\n",
    "1 1 1 1\n",
    "3000 3000 3000 3000\n",
    "1 1 1 200\n",
    "1 1 200 1\n",
    "1 1 150 150\n",
    "2900 2900 3000 3000\n",
    "5 7 5 9\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        a = draw(st.integers(1, 10))
        b = draw(st.integers(1, 10))
        dc = draw(st.integers(0, 10))
        dd = draw(st.integers(0, 10))
    elif mode == 1:
        a = draw(st.integers(1, 3000))
        b = draw(st.integers(1, 3000))
        dc = draw(st.integers(0, min(200, 3000 - a)))
        maxdd = min(3000 - b, 40000 // max(1, dc))
        dd = draw(st.integers(0, max(0, min(maxdd, 3000 - b))))
    elif mode == 2:
        a = draw(st.integers(1, 3000))
        b = draw(st.integers(1, 3000))
        dc = draw(st.integers(0, min(3, 3000 - a)))
        dd = draw(st.integers(0, min(3, 3000 - b)))
    else:
        a = draw(st.integers(1, 200))
        b = draw(st.integers(1, 200))
        dc = draw(st.integers(0, 200))
        dd = draw(st.integers(0, 200))
    c = a + dc
    d = b + dd
    return f"{a} {b} {c} {d}\n"


def inputs():
    return _gen()
