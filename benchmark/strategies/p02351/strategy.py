from hypothesis import strategies as st

EXAMPLES = [
    "3 5\n0 1 2 1\n0 2 3 2\n0 3 3 3\n1 1 2\n1 2 3\n",
    "4 3\n1 1 4\n0 1 4 1\n1 1 4\n",
    "1 1\n1 1 1\n",
    "1 1\n0 1 1 999\n",
    "1 3\n0 1 1 0\n0 1 1 999\n1 1 1\n",
    "100000 4\n0 1 100000 999\n1 1 100000\n0 50000 50000 1\n1 49999 50001\n",
    "5 6\n0 1 5 999\n0 2 4 999\n1 1 1\n1 5 5\n1 1 5\n1 3 3\n",
    "2 2\n0 2 2 5\n1 1 1\n",
]


@st.composite
def _gen(draw):
    big = draw(st.booleans())
    if big:
        n = draw(st.integers(1, 100000))
    else:
        n = draw(st.integers(1, 20))
    q = draw(st.integers(1, 150))
    lines = [f"{n} {q}"]
    for _ in range(q):
        s = draw(st.integers(1, n))
        t = draw(st.integers(s, n))
        if draw(st.booleans()):
            x = draw(st.one_of(st.integers(0, 999), st.sampled_from([0, 999])))
            lines.append(f"0 {s} {t} {x}")
        else:
            lines.append(f"1 {s} {t}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
