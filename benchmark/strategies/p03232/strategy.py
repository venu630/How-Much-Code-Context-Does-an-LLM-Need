# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2\n1 2\n",
    "1\n1\n",
    "1\n1000000000\n",
    "4\n1 1 1 1\n",
    "10\n1 2 4 8 16 32 64 128 256 512\n",
    "3\n1000000000 1000000000 1000000000\n",
    "200\n" + " ".join(str(10**9 - i) for i in range(200)) + "\n",
    "5\n5 4 3 2 1\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        n = draw(st.integers(1, 10))
    else:
        n = draw(st.integers(1, 200))
    if mode == 2:
        v = draw(st.integers(1, 10**9))
        a = [v] * n
    elif mode == 3:
        a = draw(st.lists(st.integers(10**9 - 100, 10**9), min_size=n, max_size=n))
    else:
        a = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()
