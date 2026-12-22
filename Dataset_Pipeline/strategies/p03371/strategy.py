# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1500 2000 1600 3 2\n",
    "1500 2000 1900 3 2\n",
    "1500 2000 500 90000 100000\n",
    "1 1 1 1 1\n",
    "5000 5000 5000 100000 100000\n",
    "5000 1 1 100000 1\n",
    "1 5000 2500 1 100000\n",
    "3000 2000 2500 7 7\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        A = draw(st.integers(1, 5000))
        B = draw(st.integers(1, 5000))
        C = draw(st.integers(1, 5000))
    elif mode == 1:
        # A+B near 2C
        C = draw(st.integers(1, 5000))
        target = 2 * C + draw(st.integers(-2, 2))
        target = max(2, min(10000, target))
        lo = max(1, target - 5000)
        hi = min(5000, target - 1)
        A = draw(st.integers(lo, hi))
        B = target - A
    elif mode == 2:
        # A or B larger than 2C
        C = draw(st.integers(1, 2499))
        A = draw(st.integers(2 * C, 5000))
        B = draw(st.integers(1, 5000))
        if draw(st.booleans()):
            A, B = B, A
    else:
        A = draw(st.sampled_from([1, 2, 4999, 5000]))
        B = draw(st.sampled_from([1, 2, 4999, 5000]))
        C = draw(st.sampled_from([1, 2, 2500, 4999, 5000]))
    small = draw(st.booleans())
    if small:
        X = draw(st.integers(1, 10))
        Y = draw(st.integers(1, 10))
    else:
        X = draw(st.integers(1, 100000))
        Y = draw(st.integers(1, 100000))
    if draw(st.integers(0, 4)) == 0:
        Y = X
    return f"{A} {B} {C} {X} {Y}\n"


def inputs():
    return _gen()
