import hypothesis.strategies as st


def _fmt(H, W, rows):
    return f"{H} {W}\n" + "".join(f"{a} {b}\n" for a, b in rows)


EXAMPLES = [
    "4 4\n2 4\n1 1\n2 3\n2 4\n",
    "1 1\n1 1\n",
    "3 2\n1 1\n1 1\n2 2\n",
    "3 5\n1 4\n1 4\n2 5\n",
    "5 6\n2 3\n1 5\n4 6\n1 1\n3 3\n",
    "4 3\n1 2\n3 3\n1 3\n1 1\n",
    _fmt(200, 200, [((i * 7) % 200 + 1, min(200, (i * 7) % 200 + 1 + (i % 13))) for i in range(200)]),
    _fmt(150, 10, [(1 + (i % 5), 10 - (i % 4)) if (1 + (i % 5)) <= 10 - (i % 4) else (1, 1) for i in range(150)]),
    _fmt(50, 100, [(1 + i, 100) for i in range(50)]),
]


@st.composite
def _gen(draw):
    wmode = draw(st.integers(0, 3))
    if wmode == 0:
        W = draw(st.integers(1, 5))
    elif wmode == 1:
        W = draw(st.integers(1, 20))
    else:
        W = draw(st.integers(1, 200))
    H = draw(st.integers(1, draw(st.sampled_from([5, 30, 200]))))
    rows = []
    for _ in range(H):
        m = draw(st.integers(0, 5))
        if m == 0:
            a = draw(st.integers(1, W))
            b = W
        elif m == 1:
            a = 1
            b = W
        elif m == 2:
            a = draw(st.integers(1, W))
            b = min(W, a + draw(st.integers(0, 3)))
        elif m == 3:
            a = 1
            b = draw(st.integers(1, W))
        else:
            a = draw(st.integers(1, W))
            b = draw(st.integers(a, W))
        rows.append((a, b))
    return _fmt(H, W, rows)


def inputs():
    return _gen()
