import math
import string
import itertools
from hypothesis import strategies as st


def _big_example():
    W, H = 20, 20
    rows = ["#" * W]
    for i in range(1, H - 1):
        r = ["."] * (W - 2)
        if i % 2 == 1 and 2 < i < H - 3:
            r[(i * 7) % (W - 2)] = "*"
        if i == 1:
            r[0] = "s"
        if i == H - 2:
            r[W - 3] = "g"
        rows.append("#" + "".join(r) + "#")
    rows.append("#" * W)
    return "%d %d\n" % (W, H) + "\n".join(rows) + "\n"


EXAMPLES = [
    "8 6\n########\n#..##g.#\n#*#.*#.#\n#......#\n#*s#*.*#\n########\n",
    "21 11\n#####################\n#*#*.*.*.*.*.*.*.*#*#\n#*#...............#*#\n#*#.#.#.#.#.#.#.#.#*#\n##.#.#.#.#.#.#.#.#.##\n#...................#\n##.#.#.#.#.#.#.#.#.##\n#s#.#.#.#.#.#.#.#.#g#\n#...................#\n#...................#\n#####################\n",
    "9 8\n#########\n#...#*.*#\n#.*.#...#\n#...#*.*#\n#########\n#.s....g#\n#.*#.*..#\n#########\n",
    "4 3\n####\n#sg#\n####\n",
    "3 4\n###\n#s#\n#g#\n###\n",
    "5 4\n#####\n#s*g#\n#...#\n#####\n",
    "6 5\n######\n#s..*#\n#.##.#\n#*..g#\n######\n",
    _big_example(),
]


def _build(W, H, cells, spos, gpos):
    g = [["#"] * W for _ in range(H)]
    idx = 0
    for i in range(1, H - 1):
        for j in range(1, W - 1):
            g[i][j] = cells[idx]
            idx += 1
    si, sj = spos
    gi, gj = gpos
    # carve L path
    j = sj
    step = 1 if gj >= sj else -1
    while j != gj:
        g[si][j] = "."
        j += step
    i = si
    step = 1 if gi >= si else -1
    while i != gi:
        g[i][gj] = "."
        i += step
    g[si][sj] = "s"
    g[gi][gj] = "g"
    # BFS from g and springs through floor tiles
    seen = [[False] * W for _ in range(H)]
    q = []
    for i in range(1, H - 1):
        for j in range(1, W - 1):
            if g[i][j] in "g*":
                seen[i][j] = True
                q.append((i, j))
    k = 0
    while k < len(q):
        ui, uj = q[k]
        k += 1
        for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            ni, nj = ui + di, uj + dj
            if g[ni][nj] in ".s" and not seen[ni][nj]:
                seen[ni][nj] = True
                q.append((ni, nj))
    for i in range(1, H - 1):
        for j in range(1, W - 1):
            if g[i][j] in ".s" and not seen[i][j]:
                g[i][j] = "#"
    return "%d %d\n" % (W, H) + "\n".join("".join(r) for r in g) + "\n"


@st.composite
def _maze(draw):
    W = draw(st.integers(3, 20))
    H = draw(st.integers(3, 20))
    if (W - 2) * (H - 2) < 2:
        if draw(st.booleans()):
            W = 4
        else:
            H = 4
    n = (W - 2) * (H - 2)
    wall_t = draw(st.integers(0, 5))
    spring_t = draw(st.integers(wall_t, 8))
    vals = draw(st.lists(st.integers(0, 9), min_size=n, max_size=n))
    cells = []
    for v in vals:
        if v < wall_t:
            cells.append("#")
        elif v < spring_t:
            cells.append("*")
        else:
            cells.append(".")
    sidx = draw(st.integers(0, n - 1))
    gidx = draw(st.integers(0, n - 2))
    if gidx >= sidx:
        gidx += 1
    iw = W - 2
    spos = (sidx // iw + 1, sidx % iw + 1)
    gpos = (gidx // iw + 1, gidx % iw + 1)
    return _build(W, H, cells, spos, gpos)


def inputs():
    return _maze()
