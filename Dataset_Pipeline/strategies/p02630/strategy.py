import hypothesis.strategies as st

EXAMPLES = [
    "4\n1 2 3 4\n3\n1 2\n3 4\n2 4\n",
    "4\n1 1 1 1\n3\n1 2\n2 1\n3 5\n",
    "2\n1 2\n3\n1 100\n2 100\n100 1000\n",
    "1\n1\n1\n1 2\n",
    "1\n100000\n1\n100000 1\n",
    "1\n5\n1\n6 7\n",
    "5\n100000 100000 100000 100000 100000\n3\n100000 99999\n99999 100000\n1 2\n",
    "6\n1 2 1 2 3 3\n5\n1 2\n2 3\n3 1\n1 4\n4 1\n",
]


@st.composite
def _gen(draw):
    k = draw(st.integers(1, 8))
    small = st.integers(1, k)
    big = st.integers(1, 100000)
    val = st.one_of(small, small, small, big)
    n = draw(st.integers(1, 150))
    A = [draw(val) for _ in range(n)]
    q = draw(st.integers(1, 150))
    lines = [str(n), " ".join(map(str, A)), str(q)]
    for _ in range(q):
        b = draw(val)
        c = draw(val)
        if c == b:
            c = b + 1 if b < 100000 else b - 1
        lines.append(f"{b} {c}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
