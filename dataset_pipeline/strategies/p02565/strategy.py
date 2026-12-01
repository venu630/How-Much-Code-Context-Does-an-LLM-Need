import hypothesis.strategies as st


def _fmt(n, d, pairs):
    lines = [f"{n} {d}"] + [f"{x} {y}" for x, y in pairs]
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3 2\n1 4\n2 5\n0 6\n",
    "3 3\n1 4\n2 5\n0 6\n",
    "1 0\n0 1\n",
    "1 1000000000\n0 1000000000\n",
    "2 0\n0 1\n0 1\n",
    "2 1000000000\n0 1000000000\n0 1000000000\n",
    "2 5\n0 10\n3 20\n",
    _fmt(200, 3, [(i * 2, i * 2 + 300) for i in range(200)]),
    _fmt(150, 1000000, [(i * 1000, 1000000000 - i * 7) for i in range(150)]),
    _fmt(100, 2, [(i % 10, 10 + (i * 3) % 50) for i in range(100)]),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(2, 40), st.integers(100, 200)))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        hi = draw(st.integers(1, 30))
        d = draw(st.integers(0, 10))
    elif mode == 1:
        hi = draw(st.integers(1, 2000))
        d = draw(st.integers(0, 100))
    elif mode == 2:
        hi = 10 ** 9
        d = draw(st.integers(0, 10 ** 9))
    else:
        hi = draw(st.integers(n, 20 * n + 10))
        d = draw(st.integers(0, 5))
    pairs = []
    for _ in range(n):
        x = draw(st.integers(0, hi - 1))
        y = draw(st.integers(x + 1, hi))
        pairs.append((x, y))
    return _fmt(n, d, pairs)


def inputs():
    return _gen()
