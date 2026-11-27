# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n1 2 3\n",
    "3\n1 2 2\n",
    "32\n" + " ".join(["0"] * 32) + "\n",
    "24\n1 2 5 3 3 6 1 1 8 8 0 3 3 4 6 6 4 0 7 2 5 4 6 2\n",
    "1\n0\n",
    "1\n1048575\n",
    "200\n" + " ".join(["0"] * 200) + "\n",
    "200\n" + " ".join(["5", "0"] * 100) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        pool = draw(st.lists(st.integers(0, (1 << 20) - 1), min_size=1, max_size=3))
        a = draw(st.lists(st.sampled_from(pool + [0]), min_size=n, max_size=n))
    elif mode == 1:
        a = draw(st.lists(st.integers(0, 7), min_size=n, max_size=n))
        x = 0
        for v in a[:-1]:
            x ^= v
        a[-1] = x
    else:
        a = draw(st.lists(st.integers(0, (1 << 20) - 1), min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()
