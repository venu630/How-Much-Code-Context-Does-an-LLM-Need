# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 2\n",
    "200000 1000000000\n",
    "15 6\n",
    "3 1000000000\n",
    "4 2\n",
    "4 3\n",
    "200000 2\n",
    "200000 199999\n",
    "200000 199998\n",
    "10 9\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        n = draw(st.integers(3, 30))
        k = draw(st.integers(2, 40))
    elif mode == 1:
        n = draw(st.integers(3, 200000))
        k = draw(st.integers(max(2, n - 1), 10**9))
    elif mode == 2:
        n = draw(st.integers(4, 200000))
        k = draw(st.integers(2, n - 2))
    else:
        n = draw(st.sampled_from([3, 4, 5, 199999, 200000]))
        k = draw(st.sampled_from([2, 3, n - 2 if n - 2 >= 2 else 2, n - 1, n, 10**9]))
    return f"{n} {k}\n"


def inputs():
    return _gen()
