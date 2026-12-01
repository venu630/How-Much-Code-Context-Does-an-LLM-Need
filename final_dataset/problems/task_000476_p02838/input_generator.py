from hypothesis import strategies as st

MAXV = (1 << 60) - 1

EXAMPLES = [
    "3\n1 2 3\n",
    "10\n3 1 4 1 5 9 2 6 5 3\n",
    "10\n3 14 159 2653 58979 323846 2643383 27950288 419716939 9375105820\n",
    "2\n0 0\n",
    "2\n0 %d\n" % MAXV,
    "5\n%s\n" % " ".join([str(MAXV)] * 5),
    "4\n0 0 0 0\n",
    "6\n%d 1 %d 0 %d 7\n" % (MAXV, 1 << 59, (1 << 59) - 1),
    "200\n%s\n" % " ".join(str((i * 1234567890123457) % (1 << 60)) for i in range(200)),
]


def _val():
    return st.one_of(
        st.integers(0, MAXV),
        st.integers(0, 20),
        st.integers(0, 59).map(lambda k: 1 << k),
        st.sampled_from([0, MAXV, (1 << 59), (1 << 59) - 1]),
    )


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 5), st.integers(2, 200)))
    if draw(st.booleans()):
        pool = draw(st.lists(_val(), min_size=1, max_size=4))
        arr = draw(st.lists(st.sampled_from(pool), min_size=n, max_size=n))
    else:
        arr = draw(st.lists(_val(), min_size=n, max_size=n))
    return "%d\n%s\n" % (n, " ".join(map(str, arr)))


def inputs():
    return _gen()
