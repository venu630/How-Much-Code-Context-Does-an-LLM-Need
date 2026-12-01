from hypothesis import strategies as st


def _fmt(v):
    return "0.%02d" % v


def _make(ps):
    return "%d\n%s\n" % (len(ps), " ".join(_fmt(v) for v in ps))


EXAMPLES = [
    "3\n0.30 0.60 0.80\n",
    "1\n0.50\n",
    "5\n0.42 0.01 0.42 0.99 0.42\n",
    "1\n0.01\n",
    "1\n0.99\n",
    _make([1] * 199),
    _make([99] * 199),
    _make([50] * 199),
    _make([(i * 37) % 99 + 1 for i in range(151)]),
]


@st.composite
def _gen(draw):
    k = draw(st.one_of(st.integers(0, 5), st.integers(0, 99)))
    n = 2 * k + 1
    mode = draw(st.integers(0, 3))
    if mode == 0:
        ps = draw(st.lists(st.integers(1, 99), min_size=n, max_size=n))
    elif mode == 1:
        v = draw(st.integers(1, 99))
        ps = [v] * n
    elif mode == 2:
        ps = draw(st.lists(st.sampled_from([1, 2, 49, 50, 51, 98, 99]), min_size=n, max_size=n))
    else:
        ps = draw(st.lists(st.integers(1, 10) | st.integers(90, 99), min_size=n, max_size=n))
    return _make(ps)


def inputs():
    return _gen()
