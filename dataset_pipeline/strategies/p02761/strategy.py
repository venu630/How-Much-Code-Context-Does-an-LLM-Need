import hypothesis.strategies as st

EXAMPLES = [
    "3 3\n1 7\n3 2\n1 7\n",
    "3 2\n2 1\n2 3\n",
    "3 1\n1 0\n",
    "1 0\n",
    "1 1\n1 0\n",
    "2 0\n",
    "3 0\n",
    "2 1\n2 5\n",
    "1 5\n1 9\n1 9\n1 9\n1 9\n1 9\n",
    "3 5\n1 1\n2 0\n3 0\n2 0\n1 1\n",
    "2 2\n1 0\n2 3\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 3))
    m = draw(st.integers(0, 5))
    consistent = draw(st.integers(0, 3)) > 0
    pairs = []
    if consistent:
        fixed = [draw(st.integers(0, 9)) for _ in range(n)]
        # bias leading digit to nonzero sometimes
        if n > 1 and draw(st.booleans()):
            fixed[0] = draw(st.integers(1, 9))
        for _ in range(m):
            s = draw(st.integers(1, n))
            pairs.append((s, fixed[s - 1]))
    else:
        for _ in range(m):
            s = draw(st.integers(1, n))
            c = draw(st.integers(0, 9))
            pairs.append((s, c))
    lines = ["%d %d" % (n, m)] + ["%d %d" % p for p in pairs]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
