# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4\n2 4 4 3\n",
    "2\n1 2\n",
    "6\n5 5 4 4 3 3\n",
    "2\n1000000000 1000000000\n",
    "2\n1 1\n",
    "8\n1 1 1 1 1 1 1 1\n",
    "6\n1000000000 1 500000000 999999999 2 3\n",
    "10\n10 9 8 7 6 5 4 3 2 1\n",
    "200\n" + " ".join(str((i * 7919) % 1000000000 + 1) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    half = draw(st.integers(min_value=1, max_value=100))
    n = 2 * half
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        vals = st.integers(min_value=1, max_value=3)
    elif mode == 1:
        vals = st.integers(min_value=1, max_value=10)
    elif mode == 2:
        vals = st.integers(min_value=1, max_value=10**9)
    else:
        vals = st.sampled_from([1, 10**9, 10**9 - 1, 2, 500000000])
    xs = draw(st.lists(vals, min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, xs))}\n"


def inputs():
    return _gen()
