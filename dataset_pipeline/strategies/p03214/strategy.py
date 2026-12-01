# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n1 2 3\n",
    "4\n2 5 2 5\n",
    "1\n100\n",
    "1\n1\n",
    "2\n1 100\n",
    "100\n" + " ".join(["7"] * 100) + "\n",
    "100\n" + " ".join(str((i % 100) + 1) for i in range(100)) + "\n",
    "5\n1 1 1 1 100\n",
    "6\n10 1 4 7 3 9\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=100))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        vals = draw(st.lists(st.integers(1, 100), min_size=n, max_size=n))
    elif mode == 1:
        pool = draw(st.lists(st.integers(1, 100), min_size=1, max_size=3))
        vals = draw(st.lists(st.sampled_from(pool), min_size=n, max_size=n))
    else:
        vals = draw(st.lists(st.integers(1, 10), min_size=n, max_size=n))
    return str(n) + "\n" + " ".join(map(str, vals)) + "\n"


def inputs():
    return _gen()
