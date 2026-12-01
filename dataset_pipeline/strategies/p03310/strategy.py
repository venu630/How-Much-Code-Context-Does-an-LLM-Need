# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5\n3 2 4 1 2\n",
    "10\n10 71 84 33 6 47 23 25 52 64\n",
    "7\n1 2 3 1000000000 4 5 6\n",
    "4\n1 1 1 1\n",
    "4\n1000000000 1 1000000000 1\n",
    "4\n1000000000 1000000000 1000000000 1000000000\n",
    "8\n1 1 1 1 1 1 1 1000000000\n",
    "200\n" + " ".join(str(1000000000 - i) for i in range(200)) + "\n",
    "200\n" + " ".join(str((i * 7919) % 100 + 1) for i in range(200)) + "\n",
    "6\n5 5 5 5 5 5\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=4, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=4))
    if mode == 0:
        elem = st.integers(min_value=1, max_value=10)
    elif mode == 1:
        elem = st.integers(min_value=1, max_value=10**9)
    elif mode == 2:
        elem = st.integers(min_value=10**9 - 10, max_value=10**9)
    elif mode == 3:
        elem = st.sampled_from([1, 2, 10**9])
    else:
        elem = st.integers(min_value=1, max_value=1000)
    a = draw(st.lists(elem, min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()
