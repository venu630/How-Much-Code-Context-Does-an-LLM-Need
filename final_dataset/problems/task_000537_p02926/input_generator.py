import hypothesis.strategies as st

LIM = 1000000


def _fmt(pts):
    lines = [str(len(pts))]
    for x, y in pts:
        lines.append("%d %d" % (x, y))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3\n0 10\n5 -5\n-5 -5\n",
    "5\n1 1\n1 0\n0 1\n-1 0\n0 -1\n",
    "5\n1 1\n2 2\n3 3\n4 4\n5 5\n",
    "3\n0 0\n0 1\n1 0\n",
    "1\n90447 91000\n",
    "2\n96000 -72000\n-72000 54000\n",
    "1\n-1000000 -1000000\n",
    "4\n-1000000 1000000\n-1000000 -1000000\n1000000 1000000\n1000000 -1000000\n",
    "1\n0 0\n",
    "6\n-3 0\n-5 2\n-1 -7\n0 0\n-2 9\n-4 -4\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 100))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        coord = st.integers(-LIM, LIM)
    elif mode == 1:
        coord = st.integers(-10, 10)
    elif mode == 2:
        coord = st.sampled_from([-LIM, -1, 0, 1, LIM])
    else:
        coord = st.integers(-1000, 1000)

    pts = []
    for _ in range(n):
        kind = draw(st.integers(0, 4))
        x = draw(coord)
        y = draw(coord)
        if kind <= 1:
            # bias toward x <= 0 (the region of interest)
            x = -abs(x)
        elif kind == 2:
            # points on an axis
            if draw(st.booleans()):
                x = 0
            else:
                y = 0
        pts.append((x, y))

    # guarantee at least one point with x <= 0 most of the time
    if draw(st.integers(0, 9)) < 9 and not any(px <= 0 for px, _ in pts):
        i = draw(st.integers(0, n - 1))
        pts[i] = (-abs(pts[i][0]), pts[i][1])

    return _fmt(pts)


def inputs():
    return _gen()
