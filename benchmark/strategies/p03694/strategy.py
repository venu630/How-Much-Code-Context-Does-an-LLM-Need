# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4\n2 3 7 9\n",
    "8\n3 1 4 1 5 9 2 6\n",
    "1\n0\n",
    "1\n1000\n",
    "2\n0 1000\n",
    "5\n7 7 7 7 7\n",
    "100\n" + " ".join(str((i * 37) % 1001) for i in range(100)) + "\n",
    "100\n" + " ".join("1000" for _ in range(100)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 100))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        lo = draw(st.integers(0, 1000))
        hi = draw(st.integers(lo, min(1000, lo + 5)))
        vals = draw(st.lists(st.integers(lo, hi), min_size=n, max_size=n))
    else:
        vals = draw(st.lists(st.integers(0, 1000), min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, vals))}\n"


def inputs():
    return _gen()
