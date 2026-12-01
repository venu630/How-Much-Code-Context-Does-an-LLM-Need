from hypothesis import strategies as st

MAXV = (1 << 20) - 1


def _fmt(a):
    return f"{len(a)}\n{' '.join(map(str, a))}\n"


EXAMPLES = [
    _fmt([2, 5, 4, 6]),
    _fmt([0]),
    _fmt([MAXV]),
    _fmt([0, 0, 0, 0, 0]),
    _fmt([1 << i for i in range(20)]),
    _fmt([1, 1, 1, 1, 1, 1]),
    _fmt([MAXV, 0, MAXV, 0, 0, 1, 2, 4]),
    _fmt([(i * 7 + 3) % 16 for i in range(200)]),
    _fmt([0, 1, 2, 4, 8, 3, 0, 0, 16, 32, 5]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=4))
    if mode == 0:
        bits = draw(st.integers(min_value=1, max_value=20))
        elem = st.integers(min_value=0, max_value=(1 << bits) - 1)
    elif mode == 1:
        elem = st.one_of(
            st.just(0),
            st.integers(min_value=0, max_value=19).map(lambda b: 1 << b),
        )
    elif mode == 2:
        elem = st.integers(min_value=0, max_value=MAXV)
    elif mode == 3:
        elem = st.one_of(
            st.just(0),
            st.just(0),
            st.integers(min_value=0, max_value=7),
        )
    else:
        elem = st.sampled_from([0, MAXV, 1, (1 << 19)])
    a = draw(st.lists(elem, min_size=n, max_size=n))
    return _fmt(a)


def inputs():
    return _gen()
