import hypothesis.strategies as st

EXAMPLES = [
    "1 25 25 50\n",
    "4 50 50 0\n",
    "1 100 0 0\n",
    "100000 31 41 28\n",
    "1 0 100 0\n",
    "3 1 0 99\n",
    "10 0 1 99\n",
    "7 30 20 50\n",
    "200 33 33 34\n",
    "1000 1 1 98\n",
]


@st.composite
def _probs(draw):
    kind = draw(st.integers(0, 5))
    if kind == 0:
        # C = 0
        A = draw(st.integers(0, 100))
        return A, 100 - A, 0
    if kind == 1:
        # C = 50 special branch
        A = draw(st.integers(0, 50))
        return A, 50 - A, 50
    if kind == 2:
        # one of A, B zero
        s = draw(st.integers(1, 100))
        if draw(st.booleans()):
            return s, 0, 100 - s
        return 0, s, 100 - s
    # general
    C = draw(st.integers(0, 99))
    A = draw(st.integers(0, 100 - C))
    B = 100 - C - A
    return A, B, C


@st.composite
def _gen(draw):
    which = draw(st.integers(0, 9))
    if which < 5:
        N = draw(st.integers(1, 10))
    elif which < 9:
        N = draw(st.integers(1, 300))
    else:
        N = draw(st.integers(1, 3000))
    A, B, C = draw(_probs())
    return f"{N} {A} {B} {C}\n"


def inputs():
    return _gen()
