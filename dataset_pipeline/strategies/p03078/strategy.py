# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = 10**10


def _fmt(a, b, c, k):
    return "%d %d %d %d\n%s\n%s\n%s\n" % (
        len(a), len(b), len(c), k,
        " ".join(map(str, a)), " ".join(map(str, b)), " ".join(map(str, c)))


EXAMPLES = [
    "2 2 2 8\n4 6\n1 5\n3 8\n",
    "3 3 3 5\n1 10 100\n2 20 200\n1 10 100\n",
    "10 10 10 20\n7467038376 5724769290 292794712 2843504496 3381970101 8402252870 249131806 6310293640 6690322794 6082257488\n1873977926 2576529623 1144842195 1379118507 6003234687 4925540914 3902539811 3326692703 484657758 2877436338\n4975681328 8974383988 2882263257 7690203955 514305523 6679823484 4263279310 585966808 3752282379 620585736\n",
    "1 1 1 1\n1\n1\n1\n",
    "1 1 1 1\n10000000000\n10000000000\n10000000000\n",
    _fmt([5] * 15, [5] * 15, [5] * 15, 3000),
    _fmt([MAXV - i * 37 for i in range(200)], [MAXV - i * 41 for i in range(200)],
         [MAXV - i * 43 for i in range(200)], 3000),
    _fmt([1], [7, 3], [100, 1, 50], 6),
    _fmt([i + 1 for i in range(200)], [1], [1], 200),
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        x, y, z = [draw(st.integers(1, 5)) for _ in range(3)]
    elif mode == 1:
        x, y, z = [draw(st.integers(1, 30)) for _ in range(3)]
    else:
        x, y, z = [draw(st.integers(1, 200)) for _ in range(3)]
    vmode = draw(st.integers(0, 2))
    if vmode == 0:
        v = st.integers(1, MAXV)
    elif vmode == 1:
        v = st.integers(1, 5)
    else:
        v = st.sampled_from([1, MAXV, MAXV - 1, 2])
    a = draw(st.lists(v, min_size=x, max_size=x))
    b = draw(st.lists(v, min_size=y, max_size=y))
    c = draw(st.lists(v, min_size=z, max_size=z))
    kmax = min(3000, x * y * z)
    k = draw(st.one_of(st.just(kmax), st.just(1), st.integers(1, kmax)))
    return _fmt(a, b, c, k)


def inputs():
    return _gen()
