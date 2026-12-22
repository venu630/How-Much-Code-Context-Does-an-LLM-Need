# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = (1 << 30) - 1


def _fmt(a, b):
    return "%d\n%s\n%s\n" % (len(a), " ".join(map(str, a)), " ".join(map(str, b)))


def _make(a, k, x):
    n = len(a)
    return [a[(i + k) % n] ^ x for i in range(n)]


EXAMPLES = [
    "3\n0 2 1\n1 2 3\n",
    "5\n0 0 0 0 0\n2 2 2 2 2\n",
    "6\n0 1 3 7 6 4\n1 5 4 6 2 3\n",
    "2\n1 2\n0 0\n",
    "1\n0\n0\n",
    "1\n%d\n0\n" % MAXV,
    "4\n%d 0 %d 0\n0 %d 0 %d\n" % (MAXV, MAXV, MAXV, MAXV),
    _fmt([i % 7 for i in range(200)], _make([i % 7 for i in range(200)], 3, 5)),
    _fmt([(i * 37 + 11) % 1000 for i in range(200)], [(i * 53 + 7) % 1000 for i in range(200)]),
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    vmax = draw(st.sampled_from([0, 1, 3, 7, 255, MAXV]))
    val = st.integers(0, vmax)
    if mode == 0:
        n = draw(st.integers(1, 200))
        a = draw(st.lists(val, min_size=n, max_size=n))
        b = draw(st.lists(val, min_size=n, max_size=n))
    elif mode == 1:
        n = draw(st.integers(1, 200))
        a = draw(st.lists(val, min_size=n, max_size=n))
        k = draw(st.integers(0, n - 1))
        x = draw(val)
        b = _make(a, k, x)
    elif mode == 2:
        p = draw(st.integers(1, 10))
        reps = draw(st.integers(1, max(1, 200 // p)))
        block = draw(st.lists(val, min_size=p, max_size=p))
        a = block * reps
        n = len(a)
        k = draw(st.integers(0, n - 1))
        x = draw(val)
        b = _make(a, k, x)
    else:
        n = draw(st.integers(1, 200))
        a = draw(st.lists(val, min_size=n, max_size=n))
        k = draw(st.integers(0, n - 1))
        x = draw(val)
        b = _make(a, k, x)
        i = draw(st.integers(0, n - 1))
        b[i] ^= draw(st.integers(1, MAXV))
    return _fmt(a, b)


def inputs():
    return _gen()
