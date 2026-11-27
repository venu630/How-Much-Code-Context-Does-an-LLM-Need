# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(xs):
    return "%d\n%s\n" % (len(xs), " ".join(map(str, xs)))


EXAMPLES = [
    "3\n1 5 9\n",
    "2\n4 1\n",
    "1\n1\n",
    "2\n1 4\n",
    "3\n1 2 3\n",
    "3\n7 8 9\n",
    _fmt([(i - 1) * 100 + i for i in range(1, 101)]),
    _fmt([(i - 1) * 200 + i for i in range(1, 201)]),
    _fmt(list(range(200 * 200, 200 * 200 - 200, -1))),
]


@st.composite
def _random_case(draw):
    n = draw(st.integers(min_value=1, max_value=60))
    xs = draw(st.lists(st.integers(min_value=1, max_value=n * n),
                       min_size=n, max_size=n, unique=True))
    return _fmt(xs)


@st.composite
def _yes_case(draw):
    n = draw(st.integers(min_value=1, max_value=12))
    base = []
    for v in range(1, n + 1):
        base.extend([v] * n)
    a = draw(st.permutations(base))
    cnt = [0] * (n + 1)
    xs = [0] * n
    for pos, v in enumerate(a, 1):
        cnt[v] += 1
        if cnt[v] == v:
            xs[v - 1] = pos
    return _fmt(xs)


@st.composite
def _block_case(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    order = draw(st.permutations(list(range(1, n + 1))))
    # place values in blocks in permuted order; i-th occurrence of i
    xs = [0] * n
    for b, v in enumerate(order):
        xs[v - 1] = b * n + v
    return _fmt(xs)


def inputs():
    return st.one_of(_random_case(), _yes_case(), _block_case())
