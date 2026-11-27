# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(a):
    return f"{len(a)}\n{' '.join(map(str, a))}\n"


EXAMPLES = [
    "4\n3 3 3 3\n",
    "5\n2 4 1 4 2\n",
    "6\n1 2 2 3 3 3\n",
    "1\n1000000000\n",
    "8\n2 7 1 8 2 8 1 8\n",
    "1\n1\n",
    _fmt([1] * 200),
    _fmt([200] * 200),
    _fmt([5] * 5 + [6] * 7 + [1000000000] * 3 + [1, 2, 2]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        elem = st.integers(1, 8)
    elif mode == 1:
        elem = st.one_of(st.integers(1, 10), st.integers(max(1, n - 3), n + 3))
    else:
        elem = st.one_of(st.integers(1, 10), st.integers(1, 10**9))
    a = draw(st.lists(elem, min_size=n, max_size=n))
    return _fmt(a)


def inputs():
    return _gen()
