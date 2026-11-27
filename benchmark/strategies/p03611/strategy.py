# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "7\n3 1 4 1 5 9 2\n",
    "10\n0 1 2 3 4 5 6 7 8 9\n",
    "1\n99999\n",
    "1\n0\n",
    "2\n0 0\n",
    "5\n1 1 1 1 1\n",
    "6\n0 2 4 6 8 10\n",
    "4\n99999 99998 99997 0\n",
    "200\n" + " ".join(str(i % 7) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        hi = draw(st.integers(min_value=0, max_value=20))
        vals = draw(st.lists(st.integers(min_value=0, max_value=hi), min_size=n, max_size=n))
    elif mode == 1:
        vals = draw(st.lists(st.integers(min_value=0, max_value=99999), min_size=n, max_size=n))
    elif mode == 2:
        base = draw(st.integers(min_value=0, max_value=99990))
        vals = draw(st.lists(st.integers(min_value=base, max_value=base + 9), min_size=n, max_size=n))
    else:
        hi = draw(st.integers(min_value=0, max_value=max(0, n + 2)))
        vals = draw(st.lists(st.integers(min_value=0, max_value=hi), min_size=n, max_size=n))
    return f"{n}\n" + " ".join(map(str, vals)) + "\n"


def inputs():
    return _gen()
