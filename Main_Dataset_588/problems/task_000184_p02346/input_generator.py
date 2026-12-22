import hypothesis.strategies as st


@st.composite
def _query(draw, n):
    # Bias towards getSum queries, which run the range_reduce loop.
    com = draw(st.sampled_from([0, 1, 1]))
    if com == 0:
        x = draw(st.integers(1, n))
        y = draw(st.one_of(st.integers(0, 1000), st.sampled_from([0, 1000])))
        return "0 %d %d" % (x, y)
    a = draw(st.integers(1, n))
    b = draw(st.integers(1, n))
    s, t = min(a, b), max(a, b)
    return "1 %d %d" % (s, t)


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(1, 10),
        st.integers(1, 200),
        st.sampled_from([1, 2, 3, 7, 8, 15, 16, 31, 32, 63, 64, 100000, 65535, 65536]),
        st.integers(1, 100000),
    ))
    q = draw(st.integers(1, 200))
    qs = [draw(_query(n)) for _ in range(q)]
    return "%d %d\n" % (n, q) + "\n".join(qs) + "\n"


def inputs():
    return _gen()


EXAMPLES = [
    "3 5\n0 1 1\n0 2 2\n0 3 3\n1 1 2\n1 2 2\n",
    "1 1\n1 1 1\n",
    "1 3\n0 1 1000\n1 1 1\n0 1 0\n",
    "8 6\n0 1 5\n0 8 7\n0 4 3\n1 1 8\n1 2 7\n1 4 4\n",
    "100000 5\n0 1 1000\n0 100000 1000\n1 1 100000\n1 50000 100000\n1 100000 100000\n",
    "16 8\n0 3 10\n0 9 20\n0 16 30\n1 1 16\n1 3 9\n1 4 15\n1 16 16\n1 2 3\n",
    "5 4\n1 1 5\n1 2 4\n0 3 0\n1 3 3\n",
    "65536 4\n0 65536 999\n0 32768 1\n1 32768 65536\n1 1 65535\n",
]
