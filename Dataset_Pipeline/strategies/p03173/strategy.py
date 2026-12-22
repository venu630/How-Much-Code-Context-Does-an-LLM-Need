# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4\n10 20 30 40\n",
    "5\n10 10 10 10 10\n",
    "3\n1000000000 1000000000 1000000000\n",
    "6\n7 6 8 6 1 1\n",
    "2\n1 1\n",
    "2\n1000000000 1\n",
    "10\n1 2 3 4 5 6 7 8 9 10\n",
    "12\n5 1 1000000000 3 3 3 999999999 2 7 1 1 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=30))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        vals = draw(st.lists(st.integers(1, 10), min_size=n, max_size=n))
    elif mode == 1:
        vals = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    elif mode == 2:
        v = draw(st.integers(1, 10**9))
        vals = [v] * n
    else:
        vals = draw(st.lists(st.sampled_from([1, 2, 1000, 10**9, 10**9 - 1]),
                             min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, vals))}\n"


def inputs():
    return _gen()
