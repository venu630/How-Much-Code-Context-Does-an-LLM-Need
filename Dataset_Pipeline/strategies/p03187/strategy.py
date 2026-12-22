# MASK_UNREACHABLE
import hypothesis.strategies as st


def _fmt(L, xs):
    return "%d %d\n" % (L, len(xs)) + "".join("%d\n" % x for x in xs)


EXAMPLES = [
    "10 3\n2\n7\n9\n",
    "10 6\n1\n2\n3\n6\n7\n9\n",
    "314159265 7\n21662711\n77271666\n89022761\n156626166\n160332356\n166902656\n298992265\n",
    "2 1\n1\n",
    _fmt(11, list(range(1, 11))),
    _fmt(1000000000, [1, 999999999]),
    _fmt(1000000000, [500000000]),
    _fmt(20, [5, 10, 15]),
    _fmt(1000000000, [i * 4999999 + 7 for i in range(200)]),
]


@st.composite
def _gen(draw):
    kind = draw(st.integers(0, 2))
    if kind == 0:
        L = draw(st.integers(2, 30))
    elif kind == 1:
        L = draw(st.integers(2, 1000))
    else:
        L = draw(st.integers(2, 10**9))
    maxn = min(200, L - 1)
    if draw(st.booleans()):
        maxn = min(maxn, 8)
    xs = draw(st.lists(st.integers(1, L - 1), unique=True, min_size=1, max_size=maxn))
    xs.sort()
    return _fmt(L, xs)


def inputs():
    return _gen()
