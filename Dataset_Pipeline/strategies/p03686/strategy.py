import hypothesis.strategies as st

EXAMPLES = [
    "4 4\n0 3\n2 3\n1 3\n3 4\n",
    "7 6\n0 7\n1 5\n3 6\n2 7\n1 6\n2 6\n3 7\n",
    "3 1\n1 2\n1 2\n1 2\n",
    "6 6\n1 6\n1 6\n1 5\n1 5\n2 6\n2 6\n",
    "1 1\n0 1\n",
    "1 1\n0 2\n",
    "5 3\n0 1\n0 2\n0 3\n0 3\n0 4\n",
    "8 10\n0 10\n0 9\n0 8\n0 7\n1 6\n1 5\n2 4\n2 3\n",
    "200 150\n" + "".join("0 %d\n" % (1 + (i * 37) % 151) for i in range(200)),
    "150 200\n" + "".join("%d %d\n" % (i % 5, 5 + (i * 13) % 197) for i in range(150)),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    m = draw(st.integers(1, 200))
    mode = draw(st.sampled_from(["zero", "small", "uniform", "mixed"]))
    lines = []
    for _ in range(n):
        if mode == "zero":
            l = 0
        elif mode == "small":
            l = draw(st.integers(0, min(m, 3)))
        elif mode == "uniform":
            l = draw(st.integers(0, m))
        else:
            if draw(st.booleans()):
                l = draw(st.integers(0, min(m, 2)))
            else:
                l = draw(st.integers(0, m))
        rmode = draw(st.integers(0, 3))
        if rmode == 0:
            r = m + 1
        else:
            r = draw(st.integers(l + 1, m + 1))
        lines.append("%d %d\n" % (l, r))
    return "%d %d\n" % (n, m) + "".join(lines)


def inputs():
    return _gen()
