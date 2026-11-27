import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "3 3 1\nS..\n...\n..1\n",
    "4 5 2\n.X..1\n....X\n.XX.S\n.2.X.\n",
    "10 10 9\n.X...X.S.X\n6..5X..X1X\n...XXXX..X\nX..9X...X.\n8.X2X..X3X\n...XX.X4..\nXX....7X..\nX..X..XX..\nX...X.XX..\n..X.......\n",
    "1 2 1\nS1\n",
    "2 1 1\n1\nS\n",
    "1 10 9\n987654321S\n",
    "5 5 1\nS....\nXXXX.\n.....\n.XXXX\n....1\n",
    "30 30 1\n" + "S" + "." * 29 + "\n" + ("." * 30 + "\n") * 28 + "." * 29 + "1\n",
    "3 9 9\n123456789\nXXXXXXXX.\nS........\n",
]


def _carve(grid, a, b):
    r1, c1 = a
    r2, c2 = b
    r, c = r1, c1
    step = 1 if c2 >= c1 else -1
    while c != c2:
        c += step
        if grid[r][c] == 'X':
            grid[r][c] = '.'
    step = 1 if r2 >= r1 else -1
    while r != r2:
        r += step
        if grid[r][c] == 'X':
            grid[r][c] = '.'


@st.composite
def _gen(draw):
    H = draw(st.integers(1, 40))
    W = draw(st.integers(1, 40))
    if H * W < 2:
        W = 2
    N = draw(st.integers(1, min(9, H * W - 1)))
    cells = draw(st.lists(st.integers(0, H * W - 1), min_size=N + 1,
                          max_size=N + 1, unique=True))
    density = draw(st.integers(0, 70))
    mode = draw(st.integers(0, 3))
    grid = [['.'] * W for _ in range(H)]
    if mode == 0:
        bits = draw(st.lists(st.integers(0, 99), min_size=H * W, max_size=H * W))
        for i in range(H * W):
            if bits[i] < density:
                grid[i // W][i % W] = 'X'
    elif mode == 1:
        # snake walls on alternating rows
        for r in range(1, H, 2):
            gap = 0 if (r // 2) % 2 else W - 1
            for c in range(W):
                if c != gap:
                    grid[r][c] = 'X'
    # mode 2,3: empty grid
    pts = [(x // W, x % W) for x in cells]
    for i, (r, c) in enumerate(pts):
        grid[r][c] = 'S' if i == 0 else str(i)
    for i in range(N):
        _carve(grid, pts[i], pts[i + 1])
    lines = ["%d %d %d" % (H, W, N)] + ["".join(row) for row in grid]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
