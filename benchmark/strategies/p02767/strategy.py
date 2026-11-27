# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2\n1 4\n",
    "7\n14 14 2 13 56 2 37\n",
    "1\n1\n",
    "1\n100\n",
    "3\n5 5 5\n",
    "2\n1 100\n",
    "100\n" + " ".join(["100"] * 50 + ["1"] * 50) + "\n",
    "100\n" + " ".join(str(i) for i in range(1, 101)) + "\n",
    "5\n1 2 3 4 5\n",
    "4\n1 1 100 100\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=100))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        xs = draw(st.lists(st.integers(1, 100), min_size=n, max_size=n))
    elif mode == 1:
        xs = sorted(draw(st.lists(st.integers(1, 100), min_size=n, max_size=n)))
    elif mode == 2:
        xs = draw(st.lists(st.sampled_from([1, 100]), min_size=n, max_size=n))
    else:
        lo = draw(st.integers(1, 100))
        hi = draw(st.integers(lo, min(100, lo + 3)))
        xs = draw(st.lists(st.integers(lo, hi), min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, xs))}\n"


def inputs():
    return _gen()
