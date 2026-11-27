import hypothesis.strategies as st


def _fmt(a):
    return str(len(a)) + "\n" + "".join(str(x) + "\n" for x in a)


EXAMPLES = [
    "4\n0\n1\n1\n2\n",
    "3\n1\n2\n1\n",
    "9\n0\n1\n1\n0\n1\n2\n2\n1\n2\n",
    "1\n0\n",
    "1\n1000000000\n",
    "2\n0\n2\n",
    "5\n0\n0\n0\n0\n0\n",
    _fmt(list(range(200))),
    _fmt([0] + [1] * 199),
    "6\n0\n1\n2\n0\n1\n5\n",
]


@st.composite
def _valid(draw, n_max=200):
    n = draw(st.integers(1, n_max))
    a = [0]
    for _ in range(n - 1):
        prev = a[-1]
        if draw(st.booleans()):
            a.append(prev + 1)
        else:
            a.append(draw(st.integers(0, prev)))
    return a


@st.composite
def _corrupted(draw):
    a = draw(_valid())
    i = draw(st.integers(0, len(a) - 1))
    a[i] = draw(st.integers(i + 1, i + 3)) if draw(st.booleans()) else draw(st.integers(0, 10**9))
    return a


@st.composite
def _arbitrary_small(draw):
    n = draw(st.integers(1, 30))
    return draw(st.lists(st.integers(0, 5), min_size=n, max_size=n))


@st.composite
def _big(draw):
    n = draw(st.integers(1, 50))
    return draw(st.lists(st.integers(0, 10**9), min_size=n, max_size=n))


def inputs():
    return st.one_of(
        _valid(),
        _valid(n_max=10),
        _corrupted(),
        _arbitrary_small(),
        _big(),
    ).map(_fmt)
