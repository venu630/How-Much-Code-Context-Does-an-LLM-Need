# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(t, v):
    return f"{len(t)}\n{' '.join(map(str, t))}\n{' '.join(map(str, v))}\n"


EXAMPLES = [
    "1\n100\n30\n",
    "2\n60 50\n34 38\n",
    "3\n12 14 2\n6 2 7\n",
    "1\n9\n10\n",
    "10\n64 55 27 35 76 119 7 18 49 100\n29 19 31 39 27 48 41 87 55 70\n",
    "1\n1\n1\n",
    _fmt([200] * 100, [100] * 100),
    _fmt([1] * 100, [1] * 100),
    _fmt([200, 1, 200], [100, 1, 100]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 40))
    t = draw(st.lists(st.integers(1, 200), min_size=n, max_size=n))
    v = draw(st.lists(st.integers(1, 100), min_size=n, max_size=n))
    return _fmt(t, v)


def inputs():
    return _gen()
