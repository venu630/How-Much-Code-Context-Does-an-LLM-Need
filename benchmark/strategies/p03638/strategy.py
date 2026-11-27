import hypothesis.strategies as st


def _fmt(h, w, a):
    return f"{h} {w}\n{len(a)}\n{' '.join(map(str, a))}\n"


EXAMPLES = [
    "2 2\n3\n2 1 1\n",
    "3 5\n5\n1 2 3 4 5\n",
    "1 1\n1\n1\n",
    _fmt(100, 100, [10000]),
    _fmt(1, 100, [1] * 100),
    _fmt(100, 1, [50, 1, 49]),
    _fmt(100, 100, [50] * 200),
    _fmt(10, 10, [1] * 100),
    _fmt(7, 3, [5, 1, 10, 2, 3]),
    _fmt(2, 50, [99, 1]),
]


@st.composite
def _gen(draw):
    small = draw(st.integers(0, 3)) == 0
    if small:
        h = draw(st.integers(1, 5))
        w = draw(st.integers(1, 5))
    else:
        h = draw(st.integers(1, 100))
        w = draw(st.integers(1, 100))
    total = h * w
    n = draw(st.integers(1, min(total, 200)))
    if n == 1:
        a = [total]
    else:
        cuts = draw(st.lists(st.integers(1, total - 1), min_size=n - 1,
                             max_size=n - 1, unique=True))
        cuts = sorted(cuts)
        pts = [0] + cuts + [total]
        a = [pts[i + 1] - pts[i] for i in range(n)]
    return _fmt(h, w, a)


def inputs():
    return _gen()
