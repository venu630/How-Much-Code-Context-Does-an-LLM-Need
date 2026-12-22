# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 4 9 0\n",
    "3 4 10 40\n",
    "1 1 0 0\n",
    "1000 1 0 0\n",
    "1000 1000 11 59\n",
    "5 5 0 1\n",
    "1 1000 6 0\n",
    "7 3 0 0\n",
    "1000 999 3 0\n",
    "12 12 1 5\n",
]


@st.composite
def _gen(draw):
    A = draw(st.one_of(st.integers(1, 1000), st.sampled_from([1, 2, 999, 1000])))
    B = draw(st.one_of(st.integers(1, 1000), st.sampled_from([1, 2, 999, 1000]), st.just(A)))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        H, M = 0, 0
    elif mode == 1:
        H = draw(st.sampled_from([0, 3, 6, 9, 11]))
        M = draw(st.sampled_from([0, 1, 30, 59]))
    else:
        H = draw(st.integers(0, 11))
        M = draw(st.integers(0, 59))
    return f"{A} {B} {H} {M}\n"


def inputs():
    return _gen()
