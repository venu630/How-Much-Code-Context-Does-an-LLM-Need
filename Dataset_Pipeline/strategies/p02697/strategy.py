# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 1\n",
    "7 3\n",
    "3 1\n",
    "5 2\n",
    "6 2\n",
    "8 3\n",
    "200000 99999\n",
    "199999 99999\n",
    "200000 1\n",
    "100 49\n",
]


@st.composite
def _gen(draw):
    kind = draw(st.integers(0, 3))
    if kind == 0:
        n = draw(st.integers(3, 30))
    elif kind == 1:
        n = draw(st.integers(3, 1000))
    elif kind == 2:
        n = draw(st.integers(3, 200000))
    else:
        n = draw(st.sampled_from([3, 4, 5, 6, 7, 8, 199999, 200000]))
    maxm = (n - 1) // 2
    mk = draw(st.integers(0, 2))
    if mk == 0:
        m = maxm
    elif mk == 1:
        m = 1
    else:
        m = draw(st.integers(1, maxm))
    return f"{n} {m}\n"


def inputs():
    return _gen()
