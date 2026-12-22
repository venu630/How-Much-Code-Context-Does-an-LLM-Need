from hypothesis import strategies as st

EXAMPLES = [
    "2 2\n2 1 2\n1 2\n0 1\n",
    "2 3\n2 1 2\n1 1\n1 2\n0 0 1\n",
    "5 2\n3 1 2 5\n2 2 3\n1 0\n",
    "1 1\n1 1\n0\n",
    "1 1\n1 1\n1\n",
    "10 10\n" + "".join("10 1 2 3 4 5 6 7 8 9 10\n" for _ in range(10)) + "1 0 1 0 1 0 1 0 1 0\n",
    "10 1\n1 10\n1\n",
    "3 3\n1 1\n1 2\n1 3\n1 1 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=10))
    m = draw(st.integers(min_value=1, max_value=10))
    lines = [f"{n} {m}"]
    for _ in range(m):
        mode = draw(st.integers(min_value=0, max_value=3))
        if mode == 0:
            sw = list(range(1, n + 1))
        elif mode == 1:
            sw = [draw(st.integers(min_value=1, max_value=n))]
        else:
            sw = sorted(draw(st.sets(st.integers(min_value=1, max_value=n),
                                     min_size=1, max_size=n)))
            if draw(st.booleans()):
                sw = draw(st.permutations(sw))
        lines.append(" ".join(str(x) for x in [len(sw)] + list(sw)))
    pmode = draw(st.integers(min_value=0, max_value=2))
    if pmode == 0:
        ps = [0] * m
    elif pmode == 1:
        ps = [1] * m
    else:
        ps = draw(st.lists(st.integers(min_value=0, max_value=1), min_size=m, max_size=m))
    lines.append(" ".join(str(p) for p in ps))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
