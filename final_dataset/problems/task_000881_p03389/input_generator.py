import hypothesis.strategies as st

EXAMPLES = [
    "2 5 4\n",
    "2 6 3\n",
    "31 41 5\n",
    "0 0 0\n",
    "50 50 50\n",
    "0 0 1\n",
    "1 0 0\n",
    "0 1 0\n",
    "0 50 49\n",
    "49 50 0\n",
]


@st.composite
def _mixed(draw):
    # Biased toward mixed parities so the region is executed.
    pattern = draw(st.sampled_from([(0, 0, 1), (1, 1, 0), (0, 1, 1), (1, 0, 0), (0, 1, 0), (1, 0, 1)]))
    vals = []
    for p in pattern:
        v = draw(st.integers(0, 25)) * 2 + p
        if v > 50:
            v -= 2
        vals.append(v)
    return "%d %d %d\n" % tuple(vals)


@st.composite
def _any(draw):
    a = draw(st.integers(0, 50))
    b = draw(st.integers(0, 50))
    c = draw(st.integers(0, 50))
    return "%d %d %d\n" % (a, b, c)


@st.composite
def _boundary(draw):
    vals = [draw(st.sampled_from([0, 1, 2, 48, 49, 50])) for _ in range(3)]
    return "%d %d %d\n" % tuple(vals)


def inputs():
    return st.one_of(_mixed(), _mixed(), _any(), _boundary())
