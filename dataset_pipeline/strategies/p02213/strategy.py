from hypothesis import strategies as st

SAMPLE1 = "3 3\n631\n4#2\n516\n"
SAMPLE2 = "3 3\n6#1\n##2\n516\n"
SAMPLE3 = "5 5\n61244\n2#5#3\n14641\n5#5#5\n63126\n"

EXAMPLES = [
    SAMPLE1,
    SAMPLE2,
    SAMPLE3,
    "1 1\n6\n",
    "2 1\n6\n2\n",
    "2 1\n6\n5\n",
    "2 1\n6\n3\n",
    "4 3\n634\n2#5\n153\n4#2\n",
    "2 2\n63\n2#\n",
    "4 1\n6\n2\n1\n4\n",
]


def _roll(d, mv):
    top, bot, fr, bk, lf, rt = d
    if mv == 0:  # down (+i)
        return (bk, fr, top, bot, lf, rt)
    if mv == 1:  # up (-i)
        return (fr, bk, bot, top, lf, rt)
    if mv == 2:  # right (+j)
        return (lf, rt, fr, bk, bot, top)
    # left (-j)
    return (rt, lf, fr, bk, top, bot)


DELTA = [(1, 0), (-1, 0), (0, 1), (0, -1)]


@st.composite
def _grid(draw):
    shape = draw(st.integers(0, 9))
    if shape <= 5:
        h = 2 * draw(st.integers(1, 20))
        w = 2 * draw(st.integers(0, 15)) + 1
    elif shape == 6:
        h = draw(st.integers(1, 3))
        w = draw(st.integers(1, 3))
    else:
        h = draw(st.integers(1, 40))
        w = draw(st.integers(1, 40))

    g = [[None] * w for _ in range(h)]
    for i in range(h):
        for j in range(w):
            if i % 2 == 1 and j % 2 == 1:
                g[i][j] = '#'
    g[0][0] = '6'

    mode = draw(st.integers(0, 2))
    if mode > 0:
        # simulate die walk
        d = (1, 6, 2, 5, 4, 3)
        x, y = 0, 0
        steps = draw(st.integers(0, 3 * (h + w) + 5))
        for _ in range(steps):
            mv = draw(st.sampled_from([0, 2, 0, 2, 0, 2, 1, 3]))
            dx, dy = DELTA[mv]
            nx, ny = x + dx, y + dy
            if not (0 <= nx < h and 0 <= ny < w):
                continue
            if g[nx][ny] == '#':
                continue
            nd = _roll(d, mv)
            val = str(nd[1])
            if g[nx][ny] is not None and g[nx][ny] != val:
                continue
            g[nx][ny] = val
            x, y, d = nx, ny, nd

    hash_p = draw(st.sampled_from([0, 0, 1, 2]))
    for i in range(h):
        for j in range(w):
            if g[i][j] is None:
                if hash_p and draw(st.integers(0, 9)) < hash_p:
                    g[i][j] = '#'
                else:
                    g[i][j] = draw(st.sampled_from("123456"))

    if (h, w) != (1, 1) and g[h - 1][w - 1] is not None:
        if draw(st.integers(0, 3)) == 0:
            if not (h % 2 == 0 and w % 2 == 0):
                g[h - 1][w - 1] = draw(st.sampled_from("3453451626#"))
    lines = [f"{h} {w}"] + ["".join(r) for r in g]
    return "\n".join(lines) + "\n"


def inputs():
    return _grid()
