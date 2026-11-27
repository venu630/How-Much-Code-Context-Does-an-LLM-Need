import hypothesis.strategies as st


def _fmt(arr):
    return "%d\n%s\n" % (len(arr), " ".join(map(str, arr)))


EXAMPLES = [
    "3\n10 30 20\n",
    "1\n10\n",
    "10\n5 9 5 9 8 9 3 5 4 3\n",
    "2\n1 1000000000\n",
    "2\n7 7\n",
    _fmt([5] * 50),
    _fmt(list(range(1, 201))),
    _fmt(list(range(200, 0, -1))),
    _fmt([1000000000 if i % 2 else 1 for i in range(199)]),
    _fmt([(i * 37) % 11 + 1 for i in range(150)]),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(min_value=2, max_value=8),
        st.integers(min_value=2, max_value=200),
        st.integers(min_value=1, max_value=200),
    ))
    mode = draw(st.integers(min_value=0, max_value=4))
    if mode == 0:
        vals = st.integers(min_value=1, max_value=3)
    elif mode == 1:
        vals = st.integers(min_value=1, max_value=10)
    elif mode == 2:
        vals = st.integers(min_value=1, max_value=10 ** 9)
    elif mode == 3:
        vals = st.sampled_from([1, 10 ** 9, 500000000])
    else:
        vals = st.integers(min_value=10 ** 9 - 5, max_value=10 ** 9)
    arr = draw(st.lists(vals, min_size=n, max_size=n))
    shape = draw(st.integers(min_value=0, max_value=5))
    if shape == 0:
        arr = sorted(arr)
    elif shape == 1:
        arr = sorted(arr, reverse=True)
    return _fmt(arr)


def inputs():
    return _gen()
