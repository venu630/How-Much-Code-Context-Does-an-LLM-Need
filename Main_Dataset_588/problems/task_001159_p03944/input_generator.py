import hypothesis.strategies as st

EXAMPLES = [
    "5 4 2\n2 1 1\n3 3 4\n",
    "5 4 3\n2 1 1\n3 3 4\n1 4 2\n",
    "10 10 5\n1 6 1\n4 1 3\n6 9 4\n9 4 2\n3 1 3\n",
    "1 1 1\n0 0 1\n",
    "1 1 4\n1 1 1\n0 0 2\n1 1 3\n0 0 4\n",
    "100 100 4\n0 0 1\n100 100 2\n0 0 3\n100 100 4\n",
    "100 100 4\n50 30 1\n60 70 2\n20 40 3\n90 80 4\n",
    "3 7 4\n3 0 2\n0 7 1\n2 5 4\n1 6 3\n",
]


@st.composite
def _gen(draw):
    big = draw(st.booleans())
    if big:
        W = draw(st.integers(1, 100))
        H = draw(st.integers(1, 100))
        N = draw(st.integers(1, 100))
    else:
        W = draw(st.integers(1, 10))
        H = draw(st.integers(1, 10))
        N = draw(st.integers(1, 8))
    lines = [f"{W} {H} {N}"]
    for _ in range(N):
        xv = draw(st.one_of(st.integers(0, W), st.sampled_from([0, W])))
        yv = draw(st.one_of(st.integers(0, H), st.sampled_from([0, H])))
        a = draw(st.integers(1, 4))
        lines.append(f"{xv} {yv} {a}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
