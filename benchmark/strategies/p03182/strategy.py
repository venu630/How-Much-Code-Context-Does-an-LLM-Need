import hypothesis.strategies as st

EXAMPLES = [
    "5 3\n1 3 10\n2 4 -10\n3 5 10\n",
    "3 4\n1 3 100\n1 1 -10\n2 2 -20\n3 3 -30\n",
    "1 1\n1 1 -10\n",
    "1 5\n1 1 1000000000\n1 1 1000000000\n1 1 1000000000\n1 1 1000000000\n1 1 1000000000\n",
    "6 8\n5 5 3\n1 1 10\n1 6 -8\n3 6 5\n3 4 9\n5 5 -2\n1 3 -6\n4 6 -7\n",
    "2 2\n1 2 -1000000000\n2 2 1000000000\n",
    "8 3\n1 8 0\n8 8 5\n1 1 -5\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    m = draw(st.integers(1, 200))
    mode = draw(st.sampled_from(["any", "small", "big", "pos", "neg"]))
    lines = []
    for _ in range(m):
        l = draw(st.integers(1, n))
        r = draw(st.integers(l, n))
        if mode == "small":
            a = draw(st.integers(-10, 10))
        elif mode == "big":
            a = draw(st.sampled_from([10**9, -10**9]))
        elif mode == "pos":
            a = draw(st.integers(0, 10**9))
        elif mode == "neg":
            a = draw(st.integers(-10**9, 0))
        else:
            a = draw(st.integers(-10**9, 10**9))
        lines.append(f"{l} {r} {a}")
    return f"{n} {m}\n" + "\n".join(lines) + "\n"


def inputs():
    return _gen()
