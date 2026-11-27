# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5\n4 4 9 7 5\n",
    "6\n4 5 4 3 3 5\n",
    "10\n9 4 6 1 9 6 10 6 6 8\n",
    "2\n1 1\n",
    "1\n1000000000\n",
    "3\n1000000000 999999999 999999998\n",
    "100\n" + " ".join(["7"] * 100) + "\n",
    "100\n" + " ".join(str(i) for i in range(1, 101)) + "\n",
    "3\n1 2 3\n",
    "7\n2 3 4 5 1000000000 999999999 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=100))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        v = st.integers(min_value=1, max_value=10)
    elif mode == 1:
        v = st.integers(min_value=1, max_value=100)
    else:
        v = st.integers(min_value=1, max_value=10**9)
    ls = draw(st.lists(v, min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, ls))}\n"


def inputs():
    return _gen()
