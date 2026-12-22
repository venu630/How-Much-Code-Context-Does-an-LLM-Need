from hypothesis import strategies as st


def _total(n):
    return 2 ** (n + 2) - 3


EXAMPLES = [
    "2 7\n",
    "1 1\n",
    "50 4321098765432109\n",
    "1 5\n",
    "1 2\n",
    "50 %d\n" % _total(50),
    "50 2\n",
    "3 %d\n" % ((_total(3) + 1) // 2),
    "10 %d\n" % (_total(10) - 1),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 50), st.just(50)))
    t = _total(n)
    mid = (t + 1) // 2
    choices = [
        st.integers(min_value=2, max_value=min(t, 20)),
        st.integers(min_value=max(2, t - 20), max_value=t),
        st.integers(min_value=max(2, mid - 5), max_value=min(t, mid + 5)),
        st.integers(min_value=2, max_value=t),
        st.integers(min_value=2, max_value=t),
        st.just(1),
    ]
    x = draw(st.one_of(*choices))
    return "%d %d\n" % (n, x)


def inputs():
    return _gen()
