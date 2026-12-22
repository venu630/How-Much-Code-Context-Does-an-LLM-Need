# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = 5 * 10**8

EXAMPLES = [
    "5\n2 3 1 5\n6 4 1 10\n2 3 4 4\n6 4 3 7\n8 10 5 8\n",
    "1\n1 1 1 2\n",
    "1\n1 1 2 2\n",
    "3\n500000000 500000000 1 100\n500000000 500000000 999999901 1000000000\n500000000 500000000 400000000 400000099\n",
    "2\n500000000 1 1 100\n500000000 1 499999950 500000001\n",
    "2\n1 500000000 1 100\n1 500000000 499999950 500000001\n",
    "4\n7 2 1 9\n2 7 1 9\n10 3 1 13\n3 10 1 13\n",
    "3\n123456789 98765432 111111111 111111210\n1000 999 1 1999\n999 1000 1900 1999\n",
    "3\n1 2 1 3\n2 1 1 3\n5 5 1 10\n",
]


@st.composite
def _ab(draw):
    mode = draw(st.integers(0, 5))
    if mode == 0:
        a = draw(st.integers(1, 20))
        b = draw(st.integers(1, 20))
    elif mode == 1:
        a = draw(st.integers(1, 1000))
        b = draw(st.integers(1, 1000))
    elif mode == 2:
        a = draw(st.integers(1, MAXV))
        b = draw(st.integers(1, MAXV))
    elif mode == 3:
        a = draw(st.integers(1, MAXV))
        b = draw(st.integers(1, 50))
        if draw(st.booleans()):
            a, b = b, a
    elif mode == 4:
        a = draw(st.integers(1, MAXV))
        b = max(1, min(MAXV, a + draw(st.integers(-3, 3))))
    else:
        a = draw(st.sampled_from([1, 2, MAXV, MAXV - 1]))
        b = draw(st.sampled_from([1, 2, MAXV, MAXV - 1, 3]))
    return a, b


@st.composite
def _query(draw):
    a, b = draw(_ab())
    n = a + b
    length = draw(st.integers(1, min(100, n)))
    pos = draw(st.integers(0, 3))
    if pos == 0:
        c = 1
    elif pos == 1:
        c = n - length + 1
    elif pos == 2:
        c = max(1, min(n - length + 1, n // 2 - length // 2))
    else:
        c = draw(st.integers(1, n - length + 1))
    d = c + length - 1
    return "%d %d %d %d" % (a, b, c, d)


@st.composite
def _inputs(draw):
    qs = draw(st.lists(_query(), min_size=1, max_size=30))
    return str(len(qs)) + "\n" + "\n".join(qs) + "\n"


def inputs():
    return _inputs()
