import hypothesis.strategies as st


def _fmt(x, y, p, q, r):
    return "%d %d %d %d %d\n%s\n%s\n%s\n" % (
        x, y, len(p), len(q), len(r),
        " ".join(map(str, p)), " ".join(map(str, q)), " ".join(map(str, r)))


EXAMPLES = [
    "1 2 2 2 1\n2 4\n5 1\n3\n",
    "2 2 2 2 2\n8 6\n9 1\n2 1\n",
    "2 2 4 4 4\n11 12 13 14\n21 22 23 24\n1 2 3 4\n",
    "1 1 1 1 1\n1\n1\n1000000000\n",
    "1 1 1 1 1\n1\n1\n1\n",
    "2 1 3 2 3\n1 2 3\n5 6\n100 100 100\n",
    "1 2 2 3 3\n100 1\n1 2 3\n50 60 70\n",
    "3 3 3 3 5\n1 1 1\n1 1 1\n1000000000 1000000000 1000000000 1000000000 1000000000\n",
    _fmt(150, 150, [10**9 - i for i in range(150)],
         [10**9 - 2 * i for i in range(150)],
         [10**9 - 3 * i for i in range(200)]),
]


@st.composite
def _gen(draw):
    a = draw(st.integers(1, 60))
    b = draw(st.integers(1, 60))
    c = draw(st.integers(1, 60))
    x = draw(st.integers(1, a))
    y = draw(st.integers(1, b))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        # small values, many ties
        hi_p = hi_q = hi_r = draw(st.integers(1, 10))
        lo_r = 1
    elif mode == 1:
        # colorless apples strongly preferred
        hi_p = draw(st.integers(1, 1000))
        hi_q = draw(st.integers(1, 1000))
        lo_r = draw(st.integers(1, 1000))
        hi_r = draw(st.integers(lo_r, 10**9))
    elif mode == 2:
        hi_p = hi_q = hi_r = 10**9
        lo_r = 1
    else:
        hi_p = draw(st.integers(1, 10**9))
        hi_q = draw(st.integers(1, 10**9))
        hi_r = draw(st.integers(1, 10**9))
        lo_r = 1
    p = draw(st.lists(st.integers(1, hi_p), min_size=a, max_size=a))
    q = draw(st.lists(st.integers(1, hi_q), min_size=b, max_size=b))
    r = draw(st.lists(st.integers(lo_r, hi_r), min_size=c, max_size=c))
    return _fmt(x, y, p, q, r)


def inputs():
    return _gen()
