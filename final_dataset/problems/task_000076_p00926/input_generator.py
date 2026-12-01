import hypothesis.strategies as st

EXAMPLES = [
    "10 3\n3 7\n8 9\n2 5\n",
    "10 3\n8 9\n6 7\n2 4\n",
    "10 0\n",
    "10 6\n6 7\n4 5\n2 5\n6 9\n3 5\n6 8\n",
    "1000 8\n3 4\n6 1000\n5 1000\n7 1000\n8 1000\n4 1000\n9 1000\n1 2\n",
    "1 0\n",
    "2 1\n1 2\n",
    "3 3\n1 2\n1 3\n2 3\n",
    "1000 1\n1 1000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 1000) | st.integers(1, 20))
    maxpairs = n * (n - 1) // 2
    mmax = min(200, maxpairs)
    m = draw(st.integers(0, mmax))
    if m == 0:
        return "%d 0\n" % n
    pair = st.integers(1, n - 1).flatmap(
        lambda c: st.tuples(st.just(c), st.integers(c + 1, n))
    )
    pairs = draw(st.lists(pair, min_size=m, max_size=m, unique=True))
    lines = ["%d %d" % (n, len(pairs))] + ["%d %d" % p for p in pairs]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
