# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 3 1 1\n",
    "10 7 3 4\n",
    "100000 100000 99999 99999\n",
    "100000 100000 44444 55555\n",
    "2 2 1 1\n",
    "100000 2 99999 1\n",
    "2 100000 1 99999\n",
    "100000 100000 1 1\n",
    "5 100000 4 1\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        h = draw(st.integers(2, 10))
        w = draw(st.integers(2, 10))
    elif mode == 1:
        h = draw(st.integers(2, 100000))
        w = draw(st.integers(2, 100000))
    elif mode == 2:
        h = draw(st.integers(2, 1000))
        w = draw(st.integers(2, 1000))
    else:
        h = draw(st.sampled_from([2, 3, 100000, 99999]))
        w = draw(st.sampled_from([2, 3, 100000, 99999]))
    choice_a = draw(st.integers(0, 2))
    if choice_a == 0:
        a = 1
    elif choice_a == 1:
        a = h - 1
    else:
        a = draw(st.integers(1, h - 1))
    choice_b = draw(st.integers(0, 2))
    if choice_b == 0:
        b = 1
    elif choice_b == 1:
        b = w - 1
    else:
        b = draw(st.integers(1, w - 1))
    return f"{h} {w} {a} {b}\n"


def inputs():
    return _gen()
