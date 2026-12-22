# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(X, Y, xs, ys):
    return "%d %d %d %d\n%s\n%s\n" % (len(xs), len(ys), X, Y,
                                      " ".join(map(str, xs)), " ".join(map(str, ys)))


EXAMPLES = [
    "3 2 10 20\n8 15 13\n16 22\n",
    "4 2 -48 -1\n-20 -35 -91 -23\n-22 66\n",
    "5 3 6 8\n-10 3 1 5 -100\n100 6 14\n",
    "1 1 -100 100\n-99\n99\n",
    "1 1 -100 -99\n100\n-100\n",
    "1 1 0 1\n-1\n2\n",
    _fmt(-100, 100, list(range(-99, 1)), list(range(1, 100)) + [100 - 200]),
    _fmt(-100, 100, list(range(-99, 1)), list(range(1, 100))),
    "2 2 99 100\n-100 98\n99 -100\n",
]


@st.composite
def _gen(draw):
    X = draw(st.integers(-100, 99))
    Y = draw(st.integers(X + 1, 100))
    peace = draw(st.booleans())
    if peace:
        Z = draw(st.integers(X + 1, Y))
        xpool = [v for v in range(-100, Z) if v != X]
        ypool = [v for v in range(Z, 101) if v != Y]
    else:
        xpool = [v for v in range(-100, 101) if v != X]
        ypool = [v for v in range(-100, 101) if v != Y]
    n = draw(st.integers(1, min(100, len(xpool))))
    m = draw(st.integers(1, min(100, len(ypool))))
    xs = draw(st.lists(st.sampled_from(xpool), min_size=n, max_size=n, unique=True))
    ys = draw(st.lists(st.sampled_from(ypool), min_size=m, max_size=m, unique=True))
    return _fmt(X, Y, xs, ys)


def inputs():
    return _gen()
