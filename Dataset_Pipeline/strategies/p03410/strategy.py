# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = (1 << 28) - 1


def _fmt(a, b):
    n = len(a)
    return "%d\n%s\n%s\n" % (n, " ".join(map(str, a)), " ".join(map(str, b)))


EXAMPLES = [
    _fmt([1, 2], [3, 4]),
    _fmt([4, 6, 0, 0, 3, 3], [0, 5, 6, 5, 0, 3]),
    _fmt([5], [7]),
    _fmt([0], [0]),
    _fmt([MAXV], [MAXV]),
    _fmt([MAXV] * 5, [0, 1, MAXV, 1 << 27, 3]),
    _fmt([1 << k for k in range(28)], [(1 << k) - 1 for k in range(28)]),
    _fmt([i * 1234567 % (MAXV + 1) for i in range(200)],
         [i * 7654321 % (MAXV + 1) for i in range(200)]),
]


def _val():
    return st.one_of(
        st.integers(0, MAXV),
        st.integers(0, 16),
        st.sampled_from([0, MAXV, 1 << 27, (1 << 27) - 1]),
        st.integers(0, 27).map(lambda k: 1 << k),
        st.integers(1, 28).map(lambda k: (1 << k) - 1),
    )


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 200)))
    a = draw(st.lists(_val(), min_size=n, max_size=n))
    b = draw(st.lists(_val(), min_size=n, max_size=n))
    return _fmt(a, b)


def inputs():
    return _gen()
