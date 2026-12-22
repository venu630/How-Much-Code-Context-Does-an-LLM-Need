# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(a):
    return f"{len(a)}\n{' '.join(map(str, a))}\n"


EXAMPLES = [
    "5\n1 2 1 3 7\n",
    "15\n1 3 5 2 1 3 2 8 8 6 2 6 11 1 1\n",
    "3\n1 1 1\n",
    "3\n1 2 3\n",
    "3\n100000 100000 1\n",
    _fmt(list(range(1, 202))),
    _fmt([7] * 199),
    _fmt([(i % 2) + 1 for i in range(201)]),
    _fmt([100000 - i for i in range(199)]),
]


@st.composite
def _gen(draw):
    k = draw(st.integers(1, 100))
    n = 2 * k + 1
    hi = draw(st.sampled_from([1, 2, 3, 5, 10, 50, 100000]))
    a = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    return _fmt(a)


def inputs():
    return _gen()
