# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5\n1 3 4 5 7\n",
    "15\n13 76 46 15 50 98 93 77 31 43 84 90 6 24 14\n",
    "1\n1\n",
    "1\n100\n",
    "2\n1 1\n",
    "100\n" + " ".join(["99"] * 100) + "\n",
    "100\n" + " ".join(["100"] * 100) + "\n",
    "100\n" + " ".join(str(i) for i in range(1, 101)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=100))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        vals = draw(st.lists(st.integers(1, 100), min_size=n, max_size=n))
    elif mode == 1:
        vals = draw(st.lists(st.sampled_from([1, 99, 100, 2]), min_size=n, max_size=n))
    elif mode == 2:
        v = draw(st.integers(1, 100))
        vals = [v] * n
    else:
        vals = draw(st.lists(st.integers(1, 50).map(lambda x: 2 * x - 1), min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, vals))}\n"


def inputs():
    return _gen()
