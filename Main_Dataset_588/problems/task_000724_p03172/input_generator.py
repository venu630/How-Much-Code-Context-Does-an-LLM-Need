import hypothesis.strategies as st


def _fmt(n, k, a):
    return f"{n} {k}\n" + " ".join(map(str, a)) + "\n"


EXAMPLES = [
    "3 4\n1 2 3\n",
    "1 10\n9\n",
    "2 0\n0 0\n",
    "4 100000\n100000 100000 100000 100000\n",
    _fmt(2, 5, [5, 5]),
    _fmt(100, 1000, [10] * 100),
    _fmt(100, 0, [0] * 100),
    _fmt(50, 2000, [(i * 37) % 2001 for i in range(50)]),
    _fmt(2, 7, [0, 7]),
    _fmt(10, 100, [100, 0, 50, 1, 99, 3, 100, 2, 0, 100]),
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 9))
    if mode == 0:
        n = 1
    elif mode <= 3:
        n = draw(st.integers(2, 5))
    elif mode <= 6:
        n = draw(st.integers(2, 30))
    else:
        n = draw(st.integers(2, 100))
    # keep N*K moderate
    kind = draw(st.integers(0, 3))
    if kind == 0:
        k = draw(st.integers(0, 10))
    elif kind == 1:
        k = draw(st.integers(0, 200))
    else:
        cap = max(0, min(100000, 200000 // n))
        k = draw(st.integers(0, cap))
    style = draw(st.integers(0, 3))
    if style == 0:
        a = [draw(st.integers(0, k)) for _ in range(n)]
    elif style == 1:
        a = [k] * n
    elif style == 2:
        a = [draw(st.sampled_from([0, k, k // 2, max(0, k - 1)])) for _ in range(n)]
    else:
        v = draw(st.integers(0, k))
        a = [v] * n
    return _fmt(n, k, a)


def inputs():
    return _gen()
