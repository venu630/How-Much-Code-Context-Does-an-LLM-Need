import hypothesis.strategies as st


def fmt(n, red, blue):
    lines = [str(n)]
    for a, b in red:
        lines.append(f"{a} {b}")
    for c, d in blue:
        lines.append(f"{c} {d}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3\n2 0\n3 1\n1 3\n4 2\n0 4\n5 5\n",
    "3\n0 0\n1 1\n5 2\n2 3\n3 4\n4 5\n",
    "2\n2 2\n3 3\n0 0\n1 1\n",
    "5\n0 0\n7 3\n2 2\n4 8\n1 6\n8 5\n6 9\n5 4\n9 1\n3 7\n",
    "5\n0 0\n1 1\n5 5\n6 6\n7 7\n2 2\n3 3\n4 4\n8 8\n9 9\n",
    "1\n0 0\n1 1\n",
    "1\n1 1\n0 0\n",
    "1\n0 1\n1 0\n",
    fmt(100, [(i, i) for i in range(100)], [(100 + i, 100 + i) for i in range(100)]),
    fmt(100, [(100 + i, 199 - i) for i in range(100)], [(i, 99 - i) for i in range(100)]),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 100)))
    xs = draw(st.permutations(list(range(2 * n))))
    ys = draw(st.permutations(list(range(2 * n))))
    xs = list(xs)
    ys = list(ys)
    mode = draw(st.integers(0, 3))
    if mode == 1:
        # bias: reds get smaller x
        xs = sorted(xs[:n]) and xs
        sx = sorted(xs)
        rx = draw(st.permutations(sx[:n]))
        bx = draw(st.permutations(sx[n:]))
        xs = list(rx) + list(bx)
    if mode in (1, 2):
        sy = sorted(ys)
        k = draw(st.integers(0, n))
        lowy = sy[:n]
        highy = sy[n:]
        # swap some between red and blue to vary
        ry = lowy[: n - k] + highy[:k]
        by = lowy[n - k:] + highy[k:]
        ry = list(draw(st.permutations(ry)))
        by = list(draw(st.permutations(by)))
        ys = ry + by
    red = [(xs[i], ys[i]) for i in range(n)]
    blue = [(xs[n + i], ys[n + i]) for i in range(n)]
    return fmt(n, red, blue)


def inputs():
    return _gen()
