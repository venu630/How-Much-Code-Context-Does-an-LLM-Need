import hypothesis.strategies as st


def _fmt(pts):
    lines = [str(len(pts))]
    for x, y in pts:
        lines.append("%d %d" % (x, y))
    return "\n".join(lines) + "\n"


def _examples():
    ex = []
    # Sample inputs from the statement.
    ex.append("3\n1 1\n5 1\n5 5\n")
    ex.append("2\n10 10\n20 20\n")
    ex.append(_fmt([(i, 1) for i in range(1, 6)] + [(1, j) for j in range(2, 6)]))
    # Single dot, at the maximum coordinate.
    ex.append("1\n100000 100000\n")
    # Full 10x10 grid.
    ex.append(_fmt([(x, y) for x in range(1, 11) for y in range(1, 11)]))
    # Staircase chain: each column links two consecutive y values, so many unions
    # happen and the union-by-rank tree grows.
    pts = []
    for i in range(1, 60):
        pts.append((i, i))
        pts.append((i, i + 1))
    ex.append(_fmt(pts))
    # Columns that link y-pairs in a tree shape, which produces varying ranks.
    pts = []
    x = 1
    for (a, b) in [(1, 2), (3, 4), (1, 3), (5, 6), (7, 8), (5, 7), (1, 5), (9, 10), (9, 1)]:
        pts.append((x, a))
        pts.append((x, b))
        x += 1
    ex.append(_fmt(pts))
    # One column holding many dots, plus scattered large coordinates.
    pts = [(100000, y) for y in range(1, 101)] + [(99999 - i, 100000 - i) for i in range(50)]
    ex.append(_fmt(pts))
    return ex


EXAMPLES = _examples()


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        # Small grid: lots of shared x values, so many unions.
        rx = draw(st.integers(1, 15))
        ry = draw(st.integers(1, 15))
        xs = st.integers(1, rx)
        ys = st.integers(1, ry)
        maxn = min(150, rx * ry)
    elif mode == 1:
        # Few distinct x values but many y values.
        rx = draw(st.integers(1, 5))
        ry = draw(st.integers(1, 100000))
        xs = st.integers(1, rx)
        ys = st.integers(max(1, ry - 200), ry)
        maxn = min(150, rx * (ry - max(1, ry - 200) + 1))
    elif mode == 2:
        # Fully random coordinates over the whole range.
        xs = st.integers(1, 100000)
        ys = st.integers(1, 100000)
        maxn = 150
    else:
        # Coordinates near the upper boundary.
        xs = st.integers(99990, 100000)
        ys = st.integers(99950, 100000)
        maxn = 150
    pts = draw(st.lists(st.tuples(xs, ys), min_size=1, max_size=maxn, unique=True))
    return _fmt(pts)


def inputs():
    return _gen()
