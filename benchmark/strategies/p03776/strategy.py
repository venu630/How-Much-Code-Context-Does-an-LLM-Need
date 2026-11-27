# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5 2 2\n1 2 3 4 5\n",
    "4 2 3\n10 20 10 10\n",
    "5 1 5\n1000000000000000 999999999999999 999999999999998 999999999999997 999999999999996\n",
    "1 1 1\n1\n",
    "50 1 50\n" + " ".join(["1000000000000000"] * 50) + "\n",
    "50 10 30\n" + " ".join(["7"] * 50) + "\n",
    "50 25 25\n" + " ".join([str((i % 5) + 1) for i in range(50)]) + "\n",
    "6 3 5\n5 5 4 4 4 4\n",
    "3 1 3\n2 2 2\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 50))
    a = draw(st.integers(1, n))
    b = draw(st.integers(a, n))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        vals = draw(st.lists(st.integers(1, 10**15), min_size=n, max_size=n))
    elif mode == 1:
        vals = draw(st.lists(st.integers(1, 4), min_size=n, max_size=n))
    elif mode == 2:
        x = draw(st.integers(1, 10**15))
        vals = [x] * n
    else:
        pool = draw(st.lists(st.integers(1, 10**15), min_size=1, max_size=4))
        vals = draw(st.lists(st.sampled_from(pool), min_size=n, max_size=n))
    return "%d %d %d\n%s\n" % (n, a, b, " ".join(map(str, vals)))


def inputs():
    return _gen()
