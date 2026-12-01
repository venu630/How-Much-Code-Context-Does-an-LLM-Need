import hypothesis.strategies as st

MAXV = (1 << 20) - 1


def _fmt(a):
    return f"{len(a)}\n{' '.join(map(str, a))}\n"


EXAMPLES = [
    "4\n2 5 4 6\n",
    "1\n0\n",
    "1\n1048575\n",
    "2\n1 1\n",
    "2\n1 2\n",
    "5\n0 0 0 0 0\n",
    _fmt([MAXV] * 10),
    _fmt([1 << (i % 20) for i in range(200)]),
    _fmt([(i * 37) % 8 for i in range(200)]),
    "19\n885 8 1 128 83 32 256 206 639 16 4 128 689 32 8 64 885 969 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 10), st.integers(1, 200), st.just(1)))
    mode = draw(st.integers(0, 4))
    if mode == 0:
        el = st.integers(0, 7)
    elif mode == 1:
        el = st.one_of(st.just(0), st.integers(0, 19).map(lambda k: 1 << k))
    elif mode == 2:
        el = st.integers(0, MAXV)
    elif mode == 3:
        el = st.one_of(st.just(0), st.integers(0, 3).map(lambda k: 1 << k), st.integers(0, 15))
    else:
        el = st.sampled_from([0, 1, 2, 3, MAXV, 1 << 19])
    a = draw(st.lists(el, min_size=n, max_size=n))
    return _fmt(a)


def inputs():
    return _gen()
