import hypothesis.strategies as st


@st.composite
def _line(draw, n):
    c = draw(st.integers(1, n))
    d = draw(st.integers(1, n - 1))
    if d >= c:
        d += 1
    if draw(st.booleans()):
        e = draw(st.one_of(st.integers(1, 20), st.integers(1, 1000000),
                           st.sampled_from([1, 1000000])))
        return "1 %d %d %d" % (c, d, e)
    return "0 %d %d" % (c, d)


@st.composite
def _dataset(draw):
    n = draw(st.one_of(st.integers(2, 6), st.integers(2, 100), st.sampled_from([2, 100])))
    k = draw(st.one_of(st.integers(1, 10), st.integers(1, 120)))
    lines = [draw(_line(n)) for _ in range(k)]
    return "%d %d\n" % (n, k) + "".join(l + "\n" for l in lines)


@st.composite
def _inputs(draw):
    t = draw(st.integers(1, 5))
    parts = [draw(_dataset()) for _ in range(t)]
    return "".join(parts) + "0 0\n"


def inputs():
    return _inputs()


EXAMPLES = [
    # sample
    "3 8\n1 3 1 10\n0 2 3\n1 2 3 20\n1 1 2 5\n0 3 2\n1 1 3 7\n1 2 1 9\n0 2 3\n"
    "5 16\n1 1 2 343750\n1 1 3 3343\n1 1 4 347392\n1 1 5 5497\n1 2 3 123394\n"
    "1 2 4 545492\n1 2 5 458\n1 3 4 343983\n1 3 5 843468\n1 4 5 15934\n"
    "0 2 1\n0 4 1\n0 3 2\n0 4 2\n0 4 3\n0 5 3\n0 0\n",
    # minimal: single query, no ships
    "2 1\n0 1 2\n0 0\n",
    # minimal: single ship
    "2 1\n1 1 2 1000000\n0 0\n",
    # duplicate edges, both directions, then query
    "2 5\n1 1 2 10\n1 2 1 5\n1 1 2 7\n0 1 2\n0 2 1\n0 0\n",
    # query without updates between, unreachable
    "4 5\n1 1 2 3\n0 1 2\n0 1 3\n0 3 4\n0 1 2\n0 0\n",
    # max n, chain
    "100 6\n1 1 50 1000000\n1 50 100 1000000\n0 1 100\n0 100 1\n1 1 100 1\n0 1 100\n0 0\n",
    # multiple datasets
    "3 3\n1 1 2 1\n1 2 3 1\n0 1 3\n3 2\n0 1 3\n1 1 3 4\n2 2\n1 2 1 1\n0 2 1\n0 0\n",
]
