# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(p):
    return "%d\n%s\n" % (len(p), " ".join(map(str, p)))


EXAMPLES = [
    "5\n1 3 5 4 2\n",
    "9\n9 6 3 2 5 8 7 4 1\n",
    "3\n1 2 3\n",
    "3\n2 1 3\n",
    _fmt(list(range(1, 21))),
    _fmt(list(range(20, 0, -1))),
    _fmt([1, 3, 2, 5, 4, 7, 6, 9, 8, 11, 10, 13, 12, 15, 14, 17, 16, 19, 18, 20]),
    "4\n3 1 4 2\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=3, max_value=20))
    mode = draw(st.integers(0, 3))
    base = list(range(1, n + 1))
    if mode == 0:
        p = draw(st.permutations(base))
    elif mode == 1:
        p = base
    elif mode == 2:
        p = base[::-1]
    else:
        p = base[:]
        for i in range(0, n - 1, 2):
            p[i], p[i + 1] = p[i + 1], p[i]
    return _fmt(list(p))


def inputs():
    return _gen()
