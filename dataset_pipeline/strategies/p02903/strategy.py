from hypothesis import strategies as st

EXAMPLES = [
    "3 3 1 1\n",
    "1 5 2 0\n",
    "4 4 0 2\n",
    "5 4 0 1\n",
    "1 1 0 0\n",
    "3 5 1 0\n",
    "1 6 2 0\n",
    "6 7 0 3\n",
    "100 100 50 50\n",
    "8 6 2 3\n",
]


@st.composite
def _targeted(draw):
    # exactly one of A, B is zero
    if draw(st.booleans()):
        # A = 0, B > 0; need W >= 2 to skip first branch
        H = draw(st.integers(2, 100))
        W = draw(st.integers(1, 100))
        if draw(st.booleans()):
            B = H // 2
        else:
            B = draw(st.integers(1, H // 2))
        A = 0
    else:
        # B = 0, A > 0
        W = draw(st.integers(2, 100))
        H = draw(st.sampled_from([1, 1, draw(st.integers(1, 100))]))
        A = draw(st.integers(1, W // 2))
        B = 0
    return f"{H} {W} {A} {B}\n"


@st.composite
def _general(draw):
    H = draw(st.integers(1, 100))
    W = draw(st.integers(1, 100))
    A = draw(st.integers(0, W // 2))
    B = draw(st.integers(0, H // 2))
    return f"{H} {W} {A} {B}\n"


def inputs():
    return st.one_of(_targeted(), _targeted(), _targeted(), _general())
