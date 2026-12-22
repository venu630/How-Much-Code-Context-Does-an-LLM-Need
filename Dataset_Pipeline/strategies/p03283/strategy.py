# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 3 1\n1 1\n1 2\n2 2\n1 2\n",
    "10 3 2\n1 5\n2 8\n7 10\n1 7\n3 10\n",
    "10 10 10\n1 6\n2 9\n4 5\n4 7\n4 7\n5 8\n6 6\n6 7\n7 9\n10 10\n1 8\n1 9\n1 10\n2 8\n2 9\n2 10\n3 8\n3 9\n3 10\n1 10\n",
    "1 1 1\n1 1\n1 1\n",
    "500 2 3\n1 500\n250 250\n1 500\n250 250\n1 1\n",
    "5 5 5\n3 3\n3 3\n3 3\n3 3\n3 3\n3 3\n1 2\n4 5\n1 5\n2 4\n",
]


@st.composite
def _pair(draw, n):
    a = draw(st.integers(1, n))
    b = draw(st.integers(1, n))
    if a > b:
        a, b = b, a
    return (a, b)


@st.composite
def _inputs(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 500), st.just(500)))
    m = draw(st.integers(1, 150))
    q = draw(st.integers(1, 150))
    trains = draw(st.lists(_pair(n), min_size=m, max_size=m))
    queries = draw(st.lists(_pair(n), min_size=q, max_size=q))
    lines = ["%d %d %d" % (n, m, q)]
    lines += ["%d %d" % t for t in trains]
    lines += ["%d %d" % t for t in queries]
    return "\n".join(lines) + "\n"


def inputs():
    return _inputs()
