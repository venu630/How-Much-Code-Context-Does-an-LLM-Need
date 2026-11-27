import hypothesis.strategies as st


def _fmt(pts):
    lines = [str(len(pts))] + [f"{x} {y}" for x, y in pts]
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "2\n0 0\n1 0\n",
    "3\n0 0\n0 1\n1 0\n",
    "10\n10 9\n5 9\n2 0\n0 0\n2 7\n3 3\n2 5\n10 0\n3 7\n1 9\n",
    "2\n0 0\n1000 1000\n",
    "4\n0 0\n1000 0\n0 1000\n1000 1000\n",
    _fmt([(i * 20, i * 20) for i in range(50)]),
    _fmt([(x, y) for x in range(0, 1000, 143) for y in range(0, 1000, 143)][:50]),
    "3\n0 0\n1000 0\n500 1\n",
    "5\n500 500\n501 500\n500 501\n499 500\n500 499\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 6), st.integers(2, 30), st.integers(2, 50)))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        hi = draw(st.integers(1, 20))
        # ensure enough distinct points exist
        while (hi + 1) * (hi + 1) < n:
            hi += 1
        lo = 0
    else:
        lo, hi = 0, 1000
    pts = draw(
        st.lists(
            st.tuples(st.integers(lo, hi), st.integers(lo, hi)),
            min_size=n,
            max_size=n,
            unique=True,
        )
    )
    return _fmt(pts)


def inputs():
    return _gen()
