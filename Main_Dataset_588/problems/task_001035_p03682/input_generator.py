import hypothesis.strategies as st

MAXV = 10**9


def _fmt(pts):
    return str(len(pts)) + "\n" + "".join(f"{x} {y}\n" for x, y in pts)


@st.composite
def _gen(draw):
    n = draw(st.integers(2, 200))
    mode = draw(st.sampled_from(["small", "full", "mixed", "linex", "liney", "dup"]))
    if mode == "small":
        hi = draw(st.integers(0, 20))
        c = st.integers(0, hi)
        pts = [(draw(c), draw(c)) for _ in range(n)]
    elif mode == "full":
        c = st.integers(0, MAXV)
        pts = [(draw(c), draw(c)) for _ in range(n)]
    elif mode == "mixed":
        c = st.one_of(st.integers(0, 10), st.integers(0, MAXV), st.sampled_from([0, MAXV]))
        pts = [(draw(c), draw(c)) for _ in range(n)]
    elif mode == "linex":
        x = draw(st.integers(0, MAXV))
        pts = [(x, draw(st.integers(0, MAXV))) for _ in range(n)]
    elif mode == "liney":
        y = draw(st.integers(0, MAXV))
        pts = [(draw(st.integers(0, MAXV)), y) for _ in range(n)]
    else:
        base = draw(st.lists(st.tuples(st.integers(0, 1000), st.integers(0, 1000)),
                             min_size=1, max_size=5))
        pts = [draw(st.sampled_from(base)) for _ in range(n)]
    return _fmt(pts)


def inputs():
    return _gen()


EXAMPLES = [
    "3\n1 5\n3 9\n7 8\n",
    "6\n8 3\n4 9\n12 19\n18 1\n13 5\n7 6\n",
    "2\n0 0\n0 0\n",
    "2\n0 0\n1000000000 1000000000\n",
    "4\n5 5\n5 5\n5 5\n5 5\n",
    "5\n0 1000000000\n1000000000 0\n0 0\n1000000000 1000000000\n500000000 500000000\n",
    "5\n3 0\n3 10\n3 20\n3 30\n3 40\n",
    _fmt([(i * 7919 % 1000, i * 104729 % 997) for i in range(200)]),
]
