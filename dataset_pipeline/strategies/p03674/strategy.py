# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, a):
    return f"{n}\n{' '.join(map(str, a))}\n"


EXAMPLES = [
    "3\n1 2 1 3\n",
    "1\n1 1\n",
    "32\n29 19 7 10 26 32 27 4 11 20 2 8 16 23 5 14 6 12 17 22 18 30 28 24 15 1 25 3 13 21 19 31 9\n",
    _fmt(5, [3, 1, 2, 4, 5, 3]),
    _fmt(5, [1, 1, 2, 3, 4, 5]),
    _fmt(4, [1, 2, 3, 4, 4]),
    _fmt(2, [2, 1, 2]),
    _fmt(150, list(range(1, 151)) + [75]),
    _fmt(150, [150] + list(range(1, 151))),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 6), st.integers(1, 150)))
    perm = draw(st.permutations(list(range(1, n + 1))))
    perm = list(perm)
    dup = draw(st.integers(1, n))
    pos = draw(st.integers(0, n))
    perm.insert(pos, dup)
    return _fmt(n, perm)


def inputs():
    return _gen()
