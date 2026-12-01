import hypothesis.strategies as st


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 6), st.integers(2, 30), st.integers(2, 120)))
    q = draw(st.integers(1, 150))
    vmax = draw(st.sampled_from([0, 5, 100, 10000]))
    vals = draw(st.lists(st.integers(0, vmax), min_size=n, max_size=n))
    p_relate = draw(st.sampled_from([0.2, 0.5, 0.7]))
    lines = ["%d %d" % (n, q)]
    for _ in range(q):
        x = draw(st.integers(0, n - 1))
        y = draw(st.integers(0, n - 2))
        if y >= x:
            y += 1
        t = draw(st.integers(0, 99))
        if t < p_relate * 100:
            if vals[y] < vals[x]:
                x, y = y, x
            lines.append("0 %d %d %d" % (x, y, vals[y] - vals[x]))
        else:
            lines.append("1 %d %d" % (x, y))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()


EXAMPLES = [
    "5 6\n0 0 2 5\n0 1 2 3\n1 0 1\n1 1 3\n0 1 4 8\n1 0 4\n",
    "2 1\n1 0 1\n",
    "2 1\n0 0 1 0\n",
    "2 4\n0 0 1 10000\n1 0 1\n1 1 0\n0 1 0 0\n",
    "3 6\n0 0 1 3\n0 1 2 4\n0 0 2 7\n1 0 2\n1 2 0\n1 2 1\n",
    "4 7\n0 0 1 0\n0 2 3 0\n1 0 3\n0 1 2 0\n1 0 3\n1 3 0\n0 0 3 0\n",
    "6 8\n0 0 1 1\n0 1 2 1\n0 2 3 1\n0 3 4 1\n0 4 5 1\n1 0 5\n1 5 0\n1 2 4\n",
    "5 5\n1 0 4\n1 4 0\n1 1 2\n1 3 2\n1 2 3\n",
]
