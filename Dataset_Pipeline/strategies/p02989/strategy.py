# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(d):
    return f"{len(d)}\n{' '.join(map(str, d))}\n"


EXAMPLES = [
    "6\n9 1 4 4 6 7\n",
    "8\n9 1 14 5 5 4 4 14\n",
    "14\n99592 10342 29105 78532 83018 11639 92015 77204 30914 21912 34519 80835 100000 1\n",
    "2\n1 1\n",
    "2\n1 100000\n",
    "4\n5 5 5 5\n",
    "2\n100000 100000\n",
    _fmt([1] * 100 + [100000] * 100),
]


@st.composite
def _gen(draw):
    half = draw(st.integers(min_value=1, max_value=100))
    n = 2 * half
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        d = draw(st.lists(st.integers(1, 100000), min_size=n, max_size=n))
    elif mode == 1:
        hi = draw(st.integers(1, 10))
        d = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    elif mode == 2:
        v = draw(st.integers(1, 100000))
        d = [v] * n
    else:
        split = draw(st.integers(1, 99999))
        low = draw(st.lists(st.integers(1, split), min_size=half, max_size=half))
        high = draw(st.lists(st.integers(split, 100000), min_size=half, max_size=half))
        d = draw(st.permutations(low + high))
    return _fmt(list(d))


def inputs():
    return _gen()
