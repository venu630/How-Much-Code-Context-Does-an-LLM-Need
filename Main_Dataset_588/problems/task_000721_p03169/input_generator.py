from hypothesis import strategies as st


def _fmt(a):
    return f"{len(a)}\n{' '.join(map(str, a))}\n"


EXAMPLES = [
    "3\n1 1 1\n",
    "1\n3\n",
    "2\n1 2\n",
    "10\n1 3 2 3 3 2 3 2 1 3\n",
    "1\n1\n",
    "1\n2\n",
    _fmt([3] * 60),
    _fmt([1, 2, 3] * 40),
    _fmt([2] * 50 + [1] * 30),
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 4))
    if mode == 0:
        n = draw(st.integers(1, 5))
    elif mode == 1:
        n = draw(st.integers(1, 30))
    elif mode == 2:
        n = draw(st.integers(30, 60))
    else:
        n = draw(st.integers(1, 120 if draw(st.integers(0, 4)) == 0 else 60))
    kind = draw(st.integers(0, 3))
    if kind == 0:
        v = draw(st.integers(1, 3))
        a = [v] * n
    elif kind == 1:
        vals = draw(st.lists(st.integers(1, 3), min_size=1, max_size=2, unique=True))
        a = draw(st.lists(st.sampled_from(vals), min_size=n, max_size=n))
    else:
        a = draw(st.lists(st.integers(1, 3), min_size=n, max_size=n))
    return _fmt(a)


def inputs():
    return _gen()
