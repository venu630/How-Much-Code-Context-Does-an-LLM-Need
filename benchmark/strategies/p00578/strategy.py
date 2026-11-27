# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "6\n0 1 2 1 3 2\n",
    "6\n3 2 3 0 2 0\n",
    "10\n4 1 2 1 2 3 5 4 3 2\n",
    "1\n0\n",
    "1\n1000000000\n",
    "5\n0 0 0 0 0\n",
    "7\n5 0 5 0 5 0 5\n",
    "8\n1 3 1 3 1 3 1 3\n",
    "5\n1000000000 1 1000000000 1 1000000000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        vals = st.integers(0, 5)
    elif mode == 1:
        vals = st.integers(0, 10**9)
    elif mode == 2:
        vals = st.sampled_from([0, 1, 10**9])
    else:
        vals = st.integers(0, 50)
    a = draw(st.lists(vals, min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()
